"""Resolve imports, decorated functions, descriptors and extension classes to source."""

from __future__ import annotations

import ast
import inspect
import re
from collections import defaultdict

from . import assignments
from .implementation import module_name
from .model import UNKNOWN
from .surface import declaring


def location(path, line=1):
    return f"{path}#L{line}" if path else ""


def code_object(obj):
    if isinstance(obj, (staticmethod, classmethod)):
        obj = obj.__func__
    if isinstance(obj, property):
        obj = obj.fget
    if type(obj).__name__ in ("CachedProperty", "cache_readonly"):
        obj = getattr(obj, "fget", None)
    if obj is None or obj is UNKNOWN:
        return None
    if inspect.isroutine(obj):
        return inspect.unwrap(obj)
    return obj


class SourceIndex:
    def __init__(self, c):
        self.c = c
        self.modules = {}
        self.defs = {}
        self.overloads = defaultdict(list)
        self.imports = {}
        self.assign = {}
        self.nodes = {}
        self.code_lines = {}
        self.classes = defaultdict(list)
        for path, bodies in c.definitions.items():
            if path.endswith((".py", ".pyx")):
                mod = module_name(path)
                self.modules[mod] = path
                for b in bodies:
                    key = mod + "." + b.name
                    loc = location(path, b.first)
                    self.defs.setdefault(key, loc)
                    if b.kind == "class":
                        self.classes[b.name].append((mod, loc))
            elif path.endswith(".pxi.in"):
                for b in bodies:
                    if b.kind == "class":
                        self.classes[b.name].append(
                            (module_name(path), location(path, b.first))
                        )
        for path, tree in c.info["trees"].items():
            if path.endswith(".py"):
                self.python(module_name(path), path, tree)
            else:
                self.stub(module_name(path), path, tree)
        for path in self.modules.values():
            if path.endswith(".pyx"):
                self.cython(path)

    def stub(self, mod, path, tree):
        for node in tree.body:
            if isinstance(node, ast.FunctionDef):
                self.overloads[mod + "." + node.name].append(
                    (location(path, node.lineno), node)
                )
            elif isinstance(node, ast.ClassDef):
                self.stub(mod + "." + node.name, path, node)

    def python(self, mod, path, tree):
        def scan(block, parent="", inside_function=False):
            for n in block:
                if not hasattr(n, "lineno"):
                    continue
                pos = location(path, n.lineno)
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    key = mod + "." + parent + n.name
                    self.nodes[pos] = n
                    self.code_lines[
                        path, min(x.lineno for x in [n, *n.decorator_list])
                    ] = pos
                    if any(
                        ast.unparse(dec).split(".")[-1] == "overload"
                        for dec in n.decorator_list
                    ):
                        self.overloads[key].append((pos, n))
                    elif not any(
                        isinstance(dec, ast.Attribute)
                        and dec.attr in {"setter", "deleter"}
                        for dec in n.decorator_list
                    ):
                        self.defs[key] = pos
                    scan(n.body, parent + n.name + ".", not isinstance(n, ast.ClassDef))
                elif isinstance(n, ast.ImportFrom) and not inside_function:
                    for alias in n.names:
                        local = alias.asname or alias.name
                        name = (n.module + "." if n.module else "") + alias.name
                        self.imports[(mod + "." + parent + local).rstrip(".")] = (
                            name,
                            location(path, alias.lineno),
                        )
                elif (
                    isinstance(n, (ast.Assign, ast.AnnAssign, ast.TypeAlias))
                    and not inside_function
                ):
                    targets = (
                        n.targets
                        if isinstance(n, ast.Assign)
                        else [n.name if isinstance(n, ast.TypeAlias) else n.target]
                    )
                    for target in targets:
                        if isinstance(target, ast.Name):
                            self.assign[mod + "." + parent + target.id] = pos
                            self.nodes[pos] = n
                elif isinstance(n, ast.If):
                    scan(n.body, parent, inside_function)
                    scan(n.orelse, parent, inside_function)

        scan(tree.body)

    def cython(self, path):
        mod = module_name(path)
        current = ""
        for line, s in enumerate((self.c.src / path).read_text().splitlines(), 1):
            if s and not s[0].isspace():
                current = ""
            if header := re.match(r"^(?:cdef )?class (\w+)", s):
                current = header[1]
            if m := re.match(r"^([a-zA-Z_][\w.]*)\s*=(?!=)", s):
                self.assign[mod + "." + m[1]] = location(path, line)
            if current and (
                m := re.match(
                    r"^    (?:cdef (?:readonly|public) [\w.]+ (\w+)|(\w+) *=)", s
                )
            ):
                self.assign[mod + "." + current + "." + (m[1] or m[2])] = location(
                    path, line
                )

    def follow(self, name):
        chain = []
        while name in self.imports and name not in chain:
            chain.append(name)
            name = self.imports[name][0]
        return name, self.defs.get(name) or self.assign.get(name, "")

    def cls_name(self, obj):
        if not inspect.isclass(obj):
            return ""
        module = vars(obj).get("_module_source", obj.__module__)
        key = module + "." + obj.__name__
        if key in self.defs:
            return key
        key, loc = self.follow(key)
        if loc:
            return key
        choices = self.classes.get(obj.__name__, [])
        if len(choices) == 1 and module.startswith("pandas"):
            return choices[0][0] + "." + obj.__name__
        return key

    def code(self, obj):
        code = getattr(obj, "__code__", None)
        if code is None:
            return ""
        filename = code.co_filename
        if "/pandas/" in filename:
            filename = "pandas/" + filename.rsplit("/pandas/", 1)[1]
        if filename not in self.c.definitions:
            return ""
        return self.code_lines.get(
            (filename, code.co_firstlineno), location(filename, code.co_firstlineno)
        )

    def lookup(self, e):
        c = self.c
        if "assignment" in e.origins and e.source:
            return e.source, e.source, "assignment", e.base_class + "." + e.leaf
        mod = c.modules.get(e.module)
        module = getattr(mod, "__name__", e.module)
        owner = e.owner
        leaf = e.leaf
        access = module + "." + leaf
        if owner:
            base = declaring(e.parent, leaf) if inspect.isclass(e.parent) else None
            if base:
                access = self.cls_name(base) + "." + leaf
        target, bound = self.follow(access)
        binding = self.imports.get(access, ("", bound))[1]
        if e.kind == "module":
            key = getattr(e.obj, "__name__", "")
            src = location(self.modules.get(key))
            return (
                src or binding or location(self.modules.get(module)),
                binding,
                "module",
                key,
            )
        if e.obj is not UNKNOWN:
            obj = code_object(e.obj)
            if e.kind == "accessor" and bound:
                return bound, binding, "descriptor", target
            if e.kind == "class" or e.kind == "exception":
                cls_name = self.cls_name(obj)
                if cls_name in self.defs:
                    return self.defs[cls_name], binding, "class", cls_name
            if inspect.isroutine(obj) and (pos := self.code(obj)):
                return pos, binding, "callable", target
            if bound:
                return bound, binding, "declaration", target
        if owner and leaf in {
            "__lt__",
            "__le__",
            "__eq__",
            "__ge__",
            "__gt__",
            "__ne__",
        }:
            comparison = target.rpartition(".")[0] + ".__richcmp__"
            if comparison in self.defs:
                return self.defs[comparison], binding, "comparison", comparison
        if e.manual_source:
            return e.manual_source, binding, "manual", target
        if binding:
            return binding, binding, "binding", target
        if owner and c[owner].source:
            cls = access.rpartition(".")[0]
            if cls in self.defs:
                return self.defs[cls], "", "provider class", target
            return c[owner].source, "", "owner", target
        if e.availability == "unresolved":
            return "", "", "redirect", target
        return location(self.modules.get(module)), "", "namespace", target


def collect(c):
    index = SourceIndex(c)
    assignments.collect(c, index)
    rows = []
    info = {}
    for e in sorted(c.entries.values(), key=lambda item: item.symbol.count(".")):
        source, binding, relationship, path = index.lookup(e)
        if e.availability == "unresolved":
            source, binding, relationship = "", "", "redirect"
        e.source = source
        e.binding = binding
        if not e.source and e.availability != "unresolved":
            raise ValueError("No location for " + e.symbol)
        rows.append(
            (e.symbol, e.source, relationship, e.binding, e.manual_source, path)
        )
        info[e.symbol] = (relationship, path)
    c.csv(
        "interfaces/locations.csv",
        "symbol source relation binding manual_source provider",
        rows,
    )
    c.info.update(index=index, locations=info)
