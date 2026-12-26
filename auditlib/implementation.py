"""Locate callable definitions, class bodies and declarations in the pandas release."""

from __future__ import annotations

import ast
import importlib
import re
from functools import lru_cache
from pathlib import Path
from typing import NamedTuple

from . import extension_tests
from .model import clean, sha256


class Body(NamedTuple):
    first: int
    last: int
    kind: str
    name: str


def package_files(src):
    for path in sorted((src / "pandas").rglob("*")):
        key = path.relative_to(src)
        if not path.is_file():
            continue
        if (
            "tests" in key.parts or path.name == "conftest.py"
        ) and not extension_tests.sources(key.as_posix()):
            continue
        if path.name.endswith(
            (".py", ".pyi", ".pyx", ".pxd", ".pxi.in", ".c", ".cpp", ".h", ".hpp")
        ):
            yield key.as_posix()


def module_name(path):
    return path.split(".", 1)[0].replace("/", ".").removesuffix(".__init__")


def python_nodes(tree, stub=False):
    def visit(node, prefix="", parent=None):
        if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            kind = "class" if isinstance(node, ast.ClassDef) else "function"
            if prefix and kind == "function":
                kind = "method" if isinstance(parent, ast.ClassDef) else "nested"
            if stub:
                kind = "stub"
            name = prefix + node.name
            yield Body(node.lineno, node.end_lineno, kind, name)
            prefix = name + "."
        if isinstance(node, ast.Lambda):
            if isinstance(parent, ast.Assign):
                label = ast.unparse(parent.targets[0])
            elif isinstance(parent, (ast.NamedExpr, ast.AnnAssign)):
                label = ast.unparse(parent.target)
            elif isinstance(parent, ast.keyword) and parent.arg:
                label = parent.arg + "=<lambda>"
            else:
                label = f"<lambda:{node.col_offset + 1}>"
            yield Body(node.lineno, node.end_lineno, "lambda", prefix + label)
        for child in ast.iter_child_nodes(node):
            yield from visit(child, prefix, node)

    yield from visit(tree)


def expand(text):
    """Map each expanded declaration to its Tempita source line."""
    from Cython import Tempita

    lines = text.splitlines(keepends=True)
    in_python = False
    parts = []
    for i, line in enumerate(lines, 1):
        if line.strip() == "{{py:":
            in_python = True
        if not in_python and re.match(r"\s*(?:c?def|cpdef|class|property)\s", line):
            parts.append(f"@@{i}@@")
        parts.append(line)
        if line.strip() == "}}":
            in_python = False
    marked = "".join(parts)
    code = Tempita.sub(marked)
    origins = {}
    for i, line in enumerate(code.splitlines(), 1):
        if m := re.search(r"@@(\d+)@@", line):
            origins[i] = int(m[1])
    rendered = re.sub(r"@@\d+@@", "", code)
    if rendered != Tempita.sub(text):
        raise ValueError("Template instrumentation changed the expansion")
    return rendered, origins


def cython_nodes(path, text):
    from Cython.Compiler.TreeFragment import StringParseContext, parse_from_strings

    origins = {}
    templated = path.endswith(".in")
    if templated:
        text, origins = expand(text)
    text = re.sub(r'(?m)^( *)include\s+["\x27].*', r"\1pass", text)
    name = Path(path).name.removesuffix(".in")
    ctx = StringParseContext(name)
    ctx.cpp = "enum class" in text or "cppclass" in text or "libcpp" in text
    root = parse_from_strings(
        name,
        text,
        context=ctx,
        level="module_pxd" if path.endswith(".pxd") else "module",
    )

    def walk(node, prefix=""):
        tag = type(node).__name__
        first = node.pos[1]
        if tag in {
            "DefNode",
            "CFuncDefNode",
            "CClassDefNode",
            "PyClassDefNode",
            "PropertyNode",
        }:
            match tag:
                case "CFuncDefNode":
                    name = node.declarator.declared_name()
                case "CClassDefNode":
                    name = node.class_name
                case _:
                    name = node.name
            if name:
                if templated:
                    expanded = text.splitlines()
                    while expanded[first - 1].lstrip().startswith("@"):
                        first += 1
                    first = origins[first]
                kind = (
                    "class"
                    if tag in {"CClassDefNode", "PyClassDefNode"}
                    else "property"
                    if tag == "PropertyNode"
                    else "cython"
                )
                yield Body(first, first, kind, prefix + name)
                prefix += name + "."
        if tag == "CVarDefNode" and path.endswith(".pxd"):
            for decl in node.declarators:
                if type(decl).__name__ == "CFuncDeclaratorNode":
                    yield Body(
                        first, first, "declaration", prefix + decl.declared_name()
                    )
        for attr in node.child_attrs:
            children = getattr(node, attr, None)
            if not isinstance(children, (tuple, list)):
                children = (children,)
            for child in children:
                if hasattr(child, "child_attrs"):
                    yield from walk(child, prefix)

    yield from walk(root)


@lru_cache(maxsize=2)
def parser(language):
    from tree_sitter import Language, Parser

    grammar = importlib.import_module("tree_sitter_" + language)
    return Parser(Language(grammar.language()))


def token(node):
    return clean(node.text.decode("utf-8", errors="replace"))


def native_name(node):
    leaf = node.child_by_field_name("declarator")
    while leaf:
        if leaf.type == "operator_cast":
            return token(leaf).partition("(")[0]
        if leaf.type in {
            "identifier",
            "field_identifier",
            "qualified_identifier",
            "operator_name",
            "destructor_name",
            "template_function",
            "type_identifier",
        }:
            return token(leaf)
        nxt = leaf.child_by_field_name("declarator")
        if (
            not nxt
            and leaf.type
            in {
                "parenthesized_declarator",
                "reference_declarator",
                "pointer_declarator",
            }
            and leaf.named_child_count
        ):
            nxt = leaf.named_children[0]
        leaf = nxt
    return ""


def native_nodes(text, path, c):
    raw = text.encode("utf-8")
    lang = "c" if path.endswith((".c", ".h")) else "cpp"
    tree = parser(lang).parse(raw)
    stack = [(tree.root_node, ())]
    while stack:
        node, prefix = stack.pop()
        if node.type in {
            "namespace_definition",
            "class_specifier",
            "struct_specifier",
            "union_specifier",
        } and (name := node.child_by_field_name("name")):
            prefix = (*prefix, token(name))
        if node.type in ("function_definition", "preproc_function_def"):
            macro = node.type == "preproc_function_def"
            if macro:
                name = token(node.child_by_field_name("name"))
            else:
                name = native_name(node)
            if name:
                kind = "macro" if macro else lang
                qualified = "::".join((*prefix, name))
                last = node.end_point.row + bool(node.end_point.column)
                yield Body(node.start_point.row + 1, last, kind, qualified)
            elif node.child_by_field_name("body"):
                c.alert(
                    "native declarator",
                    (path, node.start_point.row + 1, token(node)[:48]),
                )
        for child in reversed(node.named_children):
            if child.named_child_count:
                stack.append((child, prefix))


def collect(c):
    files = []
    trees = {}
    for key in package_files(c.src):
        path = c.src / key
        text = path.read_text(encoding="utf-8")
        if key.endswith((".py", ".pyi")):
            tree = ast.parse(text, filename=key)
            trees[key] = tree
            rows = python_nodes(tree, key.endswith(".pyi"))
        elif key.endswith((".pyx", ".pxd", ".pxi.in")):
            rows = cython_nodes(key, text)
        else:
            rows = native_nodes(text, key, c)
        c.definitions[key] = sorted(set(rows))
        files.append((key, len(text.splitlines()), sha256(path)))
    c.info["trees"] = trees
    c.csv("implementation/files.csv", "source lines sha256", files)
