"""Link public dispatch to compiled kernels and private capsule declarations."""

from __future__ import annotations

import ast
import ctypes
import functools
import importlib
import pkgutil
import re

from .implementation import module_name
from .locations import location
from .model import clean
from .routes import T


def capsule_name(obj):
    get_name = ctypes.pythonapi.PyCapsule_GetName
    get_name.restype = ctypes.c_char_p
    get_name.argtypes = [ctypes.py_object]
    return get_name(obj).decode("utf-8")


def builtin_capsules(c):
    import pandas

    bodies = {
        b.name: location(file, b.first)
        for file, defs in c.definitions.items()
        for b in defs
        if b.kind in {"c", "cpp"}
    }
    rows = []
    for lib in ("parser", "datetime"):
        capsule = "_pandas_" + lib + "_CAPI"
        key = "pandas." + capsule
        header = f"pandas/_libs/include/pandas/{lib}/pd_{lib}.h"
        src = f"pandas/_libs/src/{lib}/pd_{lib}.c"
        body = (c.src / src).read_text(encoding="utf-8")
        header_text = (c.src / header).read_text(encoding="utf-8")
        if (
            capsule_name(getattr(pandas, capsule)) != key
            or '"' + key + '"' not in header_text
        ):
            raise ValueError(key)
        assignments = {
            m[1]: (m[2], location(src, 1 + body.count("\n", 0, m.start())))
            for m in re.finditer(r"capi->(\w+)\s*=\s*(\w+);", body)
        }
        struct = re.search(
            r"typedef struct \{(.*?)\}\s+Pandas\w+_CAPI;", header_text, re.DOTALL
        )
        for i, member in enumerate(re.finditer(r"([^;]+);", struct[1])):
            declaration = clean(member[1])
            field = re.search(r"\(\*(\w+)\)", declaration)[1]
            symbol = key + "." + field
            lineno = 1 + header_text.count("\n", 0, struct.start(1) + member.end())
            header_pos = location(header, lineno - declaration_lines(member[1]) + 1)
            target, assignment = assignments.pop(field)
            source = bodies[target]
            rows.append(
                (key, i, symbol, declaration, header_pos, assignment, target, source)
            )
            c.target(
                symbol,
                "pandas",
                "C capsule slot",
                "capsules",
                key,
                "Compare the function pointer declaration, initializer and implementation. Check argument units, buffer ownership and error signaling.",
                value=str(i),
                source=source or assignment,
                reference="",
                scope="internal",
                evidence="capsule and header",
            )
        if assignments:
            raise ValueError(assignments)
    c.csv(
        "native/capsules.csv",
        "capsule slot contract declaration header assignment target source",
        rows,
        ordered=True,
    )


def declaration_lines(decl):
    return len(decl.strip().splitlines())


def modules(c):
    import pandas._libs

    capi = []
    signatures = []
    extensions = []
    definitions = {
        module_name(file) + "." + b.name: location(file, b.first)
        for file, defs in c.definitions.items()
        if file.endswith(".pyx")
        for b in defs
    }
    for file in c.definitions:
        if file.endswith(".pyx"):
            for template in re.findall(
                '^include "(.+?\\.pxi)"',
                (c.src / file).read_text(encoding="utf-8"),
                re.MULTILINE,
            ):
                origin = file.rsplit("/", 1)[0] + "/" + template + ".in"
                for b in c.definitions[origin]:
                    definitions[module_name(file) + "." + b.name] = location(
                        origin, b.first
                    )
    for info in sorted(
        pkgutil.walk_packages(pandas._libs.__path__, "pandas._libs."),
        key=lambda m: m.name,
    ):
        name = info.name
        module = importlib.import_module(name)
        filename = name.replace(".", "/") + ".pyx"
        default = location(filename) if filename in c.definitions else ""
        if not info.ispkg:
            extensions.append(
                (
                    name,
                    filename if default else "",
                    bool(getattr(module, "__pyx_capi__", {})),
                )
            )
        for field, capsule in sorted(getattr(module, "__pyx_capi__", {}).items()):
            key = f"{name}.__pyx_capi__[{field!r}]"
            signature = capsule_name(capsule)
            base = re.sub(r"^__pyx_fuse_[0-9_]+", "", field).split("[")[0]
            source = definitions.get(name + "." + base, "")
            capi.append(
                (
                    name,
                    field,
                    key,
                    signature,
                    source or default,
                    "definition" if source else "module" if default else "generated",
                )
            )
            c.target(
                key,
                "pandas",
                "Cython capsule",
                "cython",
                name,
                "Compare the exported type with the Cython declaration and its consumer. Inspect exception and lifetime conventions.",
                value=signature,
                source=source or default,
                reference="",
                scope="internal",
                evidence="Cython runtime",
            )
        for leaf, obj in sorted(vars(module).items()):
            for dtype, fn in sorted(
                (getattr(obj, "__signatures__", None) or {}).items()
            ):
                kernel = name + "." + leaf
                provider = fn.__module__ + "." + getattr(obj, "__name__", leaf)
                pos = definitions.get(provider, definitions.get(kernel, ""))
                key = f"{kernel}[{dtype}]"
                signatures.append(
                    (
                        kernel,
                        key,
                        dtype,
                        provider,
                        fn.__name__,
                        pos or default,
                        "definition" if pos else "module",
                    )
                )
                c.target(
                    key,
                    "pandas",
                    "specialization",
                    "loops",
                    kernel,
                    "Trace the input and accumulator dtypes, valid mask and output buffer. Compare a boundary case with exact scalar arithmetic.",
                    value=dtype,
                    source=pos or default,
                    reference="",
                    scope="internal",
                    evidence="fused signatures",
                )
    c.csv("native/extensions.csv", "module pyx exports_capsules", extensions)
    c.csv("native/cython.csv", "module field contract signature source relation", capi)
    c.csv(
        "kernels/loops.csv",
        "kernel contract dtype provider specialization source relation",
        signatures,
    )
    return definitions


def dispatch(c, definitions):
    from pandas.core.groupby.ops import WrappedCythonOp

    routes = []
    for family, entries in WrappedCythonOp._CYTHON_FUNCTIONS.items():
        for operation, fn in entries.items():
            args = ""
            if isinstance(fn, functools.partial):
                args = clean(fn.keywords)
                fn = fn.func.__name__
            kernel = "pandas._libs.groupby." + fn
            site = "pandas/core/groupby/ops.py"
            tree = c.info["trees"][site]
            registry = next(
                n
                for n in ast.walk(tree)
                if isinstance(n, (ast.Assign, ast.AnnAssign))
                and ast.unparse(n).startswith("_CYTHON_FUNCTIONS")
            )
            for cls in ("SeriesGroupBy", "DataFrameGroupBy"):
                owner = T + cls + "." + operation
                routes.append(
                    (owner, kernel, family, args, location(site, registry.lineno))
                )
    for module in ("rolling", "ewm"):
        path = f"pandas/core/window/{module}.py"
        for cls in c.info["trees"][path].body:
            if not isinstance(cls, ast.ClassDef):
                continue
            if cls.name == "RollingAndExpandingMixin":
                classes = ["Rolling", "Expanding", "RollingGroupBy", "ExpandingGroupBy"]
            elif cls.name == "ExponentialMovingWindow":
                classes = [cls.name, "ExponentialMovingWindowGroupBy"]
            else:
                classes = [cls.name]
            for fn in cls.body:
                if not isinstance(fn, ast.FunctionDef):
                    continue
                for n in ast.walk(fn):
                    if (
                        isinstance(n, ast.Attribute)
                        and isinstance(n.value, ast.Name)
                        and n.value.id == "window_aggregations"
                    ):
                        method = (
                            "apply"
                            if fn.name == "_generate_cython_apply_func"
                            else fn.name
                        )
                        kernel = "pandas._libs.window.aggregations." + n.attr
                        for owner in classes:
                            name = T + owner + "." + method
                            if name in c.entries:
                                routes.append(
                                    (
                                        name,
                                        kernel,
                                        "window",
                                        "",
                                        location(path, n.lineno),
                                    )
                                )
    for direction in ("backward", "forward", "nearest"):
        kernel = "pandas._libs.join.asof_join_" + direction + "_on_X_by_Y"
        path = "pandas/core/reshape/merge.py"
        site = next(b for b in c.definitions[path] if b.name == "_asof_by_function")
        routes.append(
            (
                "pandas.merge_asof",
                kernel,
                "asof",
                "direction=" + repr(direction),
                location(path, site.first),
            )
        )
    rows = []
    for name, kernel, family, args, site in sorted(routes):
        if name not in c.entries or kernel not in definitions:
            raise ValueError((name, kernel, site))
        contract = f"{name} -> {kernel}"
        rows.append((name, contract, kernel, family, args, site, definitions[kernel]))
        if contract not in c.targets:
            c.target(
                contract,
                name,
                "kernel",
                "dispatch",
                name,
                "Identify the inputs that reach this implementation. Check conversions before dispatch, the output mask and the fallback path.",
                source=definitions[kernel],
                reference=c[name].reference,
                evidence=family + " dispatch",
            )
    c.csv(
        "kernels/dispatch.csv",
        "symbol contract kernel family arguments site source",
        rows,
    )


def collect(c):
    builtin_capsules(c)
    dispatch(c, modules(c))
