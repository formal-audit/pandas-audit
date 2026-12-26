"""Index import-resolved names and likely receivers in the package and its tests."""

from __future__ import annotations

import ast
import re
from collections import defaultdict

from .locations import location
from .model import sha256
from .routes import SHORT, qualified_expr, receiver

RELATIONS = (
    "qualified",
    "imported",
    "provider",
    "inferred receiver",
    "test name",
    "attribute spelling",
)


def imports(c, tree):
    mapping, proof = {}, {}
    providers = c.info["providers"]
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            module = node.module or ""
        elif isinstance(node, ast.Import):
            module = ""
        else:
            continue
        for a in node.names:
            local = a.asname or a.name.split(".")[0]
            if isinstance(node, ast.ImportFrom):
                full = module + "." + a.name
            else:
                full = a.name if a.asname else local
            if full in c.entries:
                mapping[local] = full
                proof[local] = "imported" if module else "qualified"
            elif full in providers:
                mapping[local] = providers[full]
                proof[local] = "provider"
    return mapping, proof


def receivers(c, tree, bindings):
    result = bindings.copy()
    for n in ast.walk(tree):
        if isinstance(n, (ast.Assign, ast.AnnAssign)) and n.value is not None:
            var = n.targets[0] if isinstance(n, ast.Assign) else n.target
            if not isinstance(var, ast.Name):
                continue
            target = receiver(n.value, result)
            if target and target in c.entries:
                result[var.id] = target
    return result


def roots(expr):
    while isinstance(expr, (ast.Attribute, ast.Subscript, ast.Call)):
        expr = expr.func if isinstance(expr, ast.Call) else expr.value
    return expr.id if isinstance(expr, ast.Name) else ""


def mentions(c, path, tree, is_test):
    bound, explanation = imports(c, tree)
    direct = {**(SHORT if is_test else {}), **bound}
    methods = c.info["method_names"]
    module_candidates = c.info["paths_by_test"]
    found = {}

    def add(name, relation, lineno, caller, form):
        if name not in c.entries:
            return
        key = (name, caller)
        entry = (RELATIONS.index(relation), lineno, form)
        if key not in found or entry < found[key]:
            found[key] = entry

    for top in tree.body:
        nodes = [top]
        if isinstance(top, ast.ClassDef):
            nodes = [
                n
                for n in top.body
                if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
            ]
        for n in nodes:
            if not isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            caller = (top.name + "." if top is not n else "") + n.name
            if is_test and n.name.startswith("test_"):
                for name in module_candidates.get(path, ()):
                    leaf = c[name].leaf
                    if re.search(
                        r"(?:^|_)" + re.escape(leaf.lower()) + r"(?:_|$)",
                        n.name[5:].lower(),
                    ):
                        add(name, "test name", n.lineno, caller, "name")
            aliases = receivers(c, n, direct)
            for sub in ast.walk(n):
                if not isinstance(sub, (ast.Call, ast.Attribute)):
                    continue
                child = sub.func if isinstance(sub, ast.Call) else sub
                if not isinstance(child, (ast.Name, ast.Attribute)):
                    continue
                key = qualified_expr(child, aliases)
                if key in c.entries:
                    root = roots(child)
                    how = explanation.get(root, "inferred receiver")
                    if (
                        isinstance(child, ast.Attribute)
                        and not isinstance(child.value, ast.Name)
                        and any(
                            isinstance(x, (ast.Call, ast.Subscript))
                            for x in ast.walk(child.value)
                        )
                    ):
                        how = "inferred receiver"
                    add(
                        key,
                        how,
                        sub.lineno,
                        caller,
                        "call" if isinstance(sub, ast.Call) else "access",
                    )
                elif (
                    is_test
                    and isinstance(child, ast.Attribute)
                    and child.attr in methods
                ):
                    for name in methods[child.attr]:
                        if name in module_candidates.get(path, ()):
                            add(
                                name,
                                "attribute spelling",
                                sub.lineno,
                                caller,
                                "attribute",
                            )

    for (name, caller), (score, line, form) in sorted(found.items()):
        yield (
            name,
            "test" if is_test else "package",
            RELATIONS[score],
            location(path, line),
            caller,
            form,
        )


def topic_paths(e):
    name = e.symbol.lower()
    if e.owner in {"pandas.Series", "pandas.DataFrame"}:
        yield e.owner.split(".")[-1].lower().replace("dataframe", "frame")
        if e.leaf in {"loc", "at", "iloc", "iat", "__getitem__", "__setitem__"}:
            yield "indexing"
    for term, directory in (
        ("groupby", "groupby"),
        ("resampler", "resample"),
        ("rolling", "window"),
        ("expanding", "window"),
        ("exponentialmoving", "window"),
        ("window", "window"),
        ("index", "indexes"),
        ("series.str", "strings"),
        ("arrays.", "arrays"),
        ("offsets.", "tseries"),
        ("types.", "dtypes"),
        ("timestamp", "scalar/timestamp"),
        ("timedelta", "scalar/timedelta"),
        ("period", "scalar/period"),
        ("interval", "scalar/interval"),
        ("categorical", "arrays/categorical"),
        ("util.hash", "util"),
        ("style", "io/formats/style"),
        ("plot", "plotting"),
        ("testing.", "util"),
        ("datetime", "tools"),
        ("extension", "extension"),
        ("options", "config"),
    ):
        if term in name:
            yield directory
    if e.leaf.startswith(("to_", "read_")):
        suffix = e.leaf.split("_", 1)[1]
        yield "io/" + {
            "table": "parser",
            "fwf": "parser",
            "csv": "parser",
            "hdf": "pytables",
        }.get(suffix, suffix)
    if e.leaf in {
        "merge",
        "merge_asof",
        "merge_ordered",
        "join",
        "concat",
        "melt",
        "pivot",
        "pivot_table",
        "crosstab",
        "cut",
        "qcut",
    }:
        yield "reshape"


def collect(c):
    sources, refs = [], []
    providers = {}
    methods = defaultdict(set)
    by_topic = defaultdict(set)
    for e in c.entries.values():
        if not e.public or e.progress != e.symbol:
            continue
        path = c.info["locations"][e.symbol][1]
        providers.setdefault(path, e.symbol)
        if e.owner:
            methods[e.leaf].add(e.symbol)
        if e.leaf.startswith("_"):
            continue
        for folder in topic_paths(e):
            by_topic[folder].add(e.symbol)
    test_root = c.src / "pandas/tests"
    tests = [
        p.relative_to(c.src).as_posix() for p in sorted(test_root.rglob("test_*.py"))
    ]
    candidates = {}
    extension_tests = [
        path for path in c.info["trees"] if path.startswith("pandas/tests/")
    ]
    for path in tests + extension_tests:
        local = path.removeprefix("pandas/tests/")
        candidates[path] = set().union(
            *(
                group
                for folder, group in by_topic.items()
                if local.startswith(folder + "/")
            )
        )
    c.info.update(providers=providers, method_names=methods, paths_by_test=candidates)
    for path in tests:
        text = (c.src / path).read_text(encoding="utf-8")
        sources.append((path, len(text.splitlines()), sha256(c.src / path)))
        refs.extend(mentions(c, path, ast.parse(text, filename=path), True))
    for path, tree in c.info["trees"].items():
        if path.endswith(".py"):
            refs.extend(mentions(c, path, tree, path in extension_tests))
    selected = defaultdict(list)
    for symbol, category, relation, src, caller, form in refs:
        if category == "test":
            path, line = src.split("#L")
            leaf = c[symbol].leaf.lower()
            matched = bool(
                re.search(r"(?:^|_)" + re.escape(leaf) + r"(?:_|$)", caller.lower())
            )
            topic = symbol in candidates[path]
            score = (
                not caller.split(".")[-1].startswith("test_"),
                RELATIONS.index(relation) >= 4,
                not matched,
                not topic,
                form != "call",
                RELATIONS.index(relation),
                path,
                int(line),
            )
            selected[symbol].append((score, src, relation, caller))
    links = []
    for e in c.entries.values():
        options = [(e.symbol, "")]
        if e.alias:
            options.append((e.alias, "alias"))
        if e.progress != e.symbol:
            options.append((e.progress, "shared method"))
        path = c.info["locations"][e.symbol][1]
        if path in providers and providers[path] != e.symbol:
            options.append((providers[path], "provider"))
        if e.owner:
            options.append((e.owner, "owner"))
            if c[e.owner].alias:
                options.append((c[e.owner].alias, "owner alias"))
        for symbol, related in options:
            if symbol not in selected:
                continue
            _, src, relation, caller = min(selected[symbol])
            if related:
                relation = related + " / " + relation
            e.tests = src
            links.append((e.symbol, symbol, relation, src, caller))
            break
    c.csv("release/test-files.csv", "source lines sha256", sources)
    c.csv(
        "interfaces/references.csv", "symbol category relation source caller form", refs
    )
    c.csv("interfaces/test-links.csv", "symbol target relation source caller", links)
