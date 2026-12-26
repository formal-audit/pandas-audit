"""Check discovery against independent release evidence and public descriptors."""

from __future__ import annotations

import ast
import inspect
from collections import defaultdict

from .locations import location
from .model import UNKNOWN
from .surface import declaring, qualified

NAMESPACE_TESTS = {
    "allowed_api_dirs": "pandas.api",
    "allowed_typing": "pandas.api.typing",
    "allowed_api_types": "pandas.api.types",
    "allowed_api_interchange": "pandas.api.interchange",
    "allowed_api_indexers": "pandas.api.indexers",
    "allowed_api_extensions": "pandas.api.extensions",
    "allowed_api_executors": "pandas.api.executors",
    "allowed_api_aliases": "pandas.api.typing.aliases",
}


def api_tests(c):
    file = "pandas/tests/api/test_api.py"
    tree = ast.parse((c.src / file).read_text(encoding="utf-8"))
    expected = defaultdict(dict)
    for cls in tree.body:
        if not isinstance(cls, ast.ClassDef):
            continue
        for stmt in cls.body:
            if not isinstance(stmt, (ast.AnnAssign, ast.Assign)) or not isinstance(
                stmt.value, ast.List
            ):
                continue
            key = ast.unparse(
                stmt.target if isinstance(stmt, ast.AnnAssign) else stmt.targets[0]
            )
            if (
                cls.name == "TestPDApi"
                and key not in ("ignored", "private_lib", "private_modules")
                and not key.startswith("deprecated")
            ):
                module = "pandas"
            elif cls.name == "TestApi" and key in NAMESPACE_TESTS:
                module = NAMESPACE_TESTS[key]
            elif cls.name == "TestTesting" and key == "funcs":
                module = "pandas.testing"
            else:
                continue
            for child in stmt.value.elts:
                expected[module][ast.literal_eval(child)] = (
                    cls.name + "." + key,
                    location(file, child.lineno),
                )
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Call)
            and ast.unparse(node.func) == "self.check"
            and node.args
            and ast.unparse(node.args[0]) == "pd.util"
        ):
            ignored = ast.literal_eval(
                next(k.value for k in node.keywords if k.arg == "ignored")
            )
            for child in node.args[1].elts:
                expected["pandas.util"][ast.literal_eval(child)] = (
                    "TestUtil.test_util",
                    location(file, child.lineno),
                )
    if set(expected) != {
        "pandas",
        "pandas.util",
        "pandas.testing",
        *NAMESPACE_TESTS.values(),
    }:
        raise ValueError(("Unrecognized API test namespace", set(expected)))
    rows = []
    for module, names in sorted(expected.items()):
        obj = c.modules[module]
        if module == "pandas":
            declared = set(obj.__all__)
        elif module == "pandas.util":
            declared = {n for n in dir(obj) if not n.startswith("_")} - set(ignored)
        else:
            declared = {
                k for k in dir(obj) if not k.startswith("_") and k != "annotations"
            }
        if declared != names.keys():
            raise ValueError((module, declared ^ names.keys()))
        for name, (group, src) in sorted(names.items()):
            full = module + "." + name
            if full not in c.entries or not c[full].public:
                raise ValueError("Missing test-listed interface " + full)
            rows.append((full, module, group, src))
    c.csv("release/api-tests.csv", "symbol module expectation source", rows)


def export_check(c):
    rows = []
    for file, tree in c.info["trees"].items():
        if not file.endswith(".py"):
            continue
        module = file.removesuffix(".py").removesuffix("/__init__").replace("/", ".")
        if any(
            part.startswith("_") or part in {"core", "compat"}
            for part in module.split(".")
        ):
            continue
        for stmt in ast.walk(tree):
            if (
                isinstance(stmt, ast.Assign)
                and ast.unparse(stmt.targets[0]) == "__all__"
                and module not in c.modules
            ):
                raise ValueError("Unmapped export namespace " + module)
    for module, obj in c.modules.items():
        for name in getattr(obj, "__all__", ()):
            full = module + "." + name
            if full not in c.entries or not c[full].public:
                raise ValueError(full)
            e = c[full]
            rows.append((full, module, e.kind, e.scope))
    c.csv("interfaces/exports.csv", "symbol module kind scope", rows)


def member_check(c):
    rows = []
    for e in c.entries.values():
        if (
            not e.public
            or e.kind not in {"class", "accessor", "exception", "type alias"}
            or not inspect.isclass(e.obj)
        ):
            continue
        cls = e.obj
        direct = set(dir(cls))
        inherited = {name for base in cls.__mro__ for name in vars(base)}
        for leaf in sorted(direct | inherited):
            if leaf.startswith("_"):
                continue
            base = declaring(cls, leaf)
            name = e.symbol + "." + leaf
            member = c.entries.get(name)
            if member:
                status = member.scope
            elif base is object:
                status = "object"
            elif leaf not in direct:
                status = "hidden by directory"
            elif base is None and inspect.getattr_static(cls, leaf, UNKNOWN) is UNKNOWN:
                status = "dynamic"
            elif base is None and leaf in {"register", "mro"}:
                status = "metaclass"
            else:
                raise ValueError("Missing public member " + name)
            rows.append(
                (
                    e.symbol,
                    leaf,
                    qualified(base) if base else "",
                    status,
                    name if member else "",
                )
            )
    c.csv(
        "interfaces/class-scan.csv",
        "owner name declaring_class resolution symbol",
        rows,
    )


def collect(c):
    api_tests(c)
    export_check(c)
    member_check(c)
