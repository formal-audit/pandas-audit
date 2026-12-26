"""Walk an installed pandas wheel independently of the checklist generator."""

from __future__ import annotations

import argparse
import importlib
import importlib.metadata
import inspect
import os
import sys
import warnings
from pathlib import Path

from auditlib.lookup import PUBLIC, Index
from auditlib.model import ROOT, TAG, VERSION, read


def discover():
    dist = importlib.metadata.distribution("pandas")
    if dist.version != VERSION or not dist.files:
        raise ValueError("Install the pinned pandas wheel")
    for file in dist.files:
        if file.parts[0] != "pandas" or file.suffix != ".py":
            continue
        name = ".".join(file.with_suffix("").parts).removesuffix(".__init__")
        yield name, file


def interchange_paths():
    """Follow the column and buffer results independently of protocol declarations."""
    from enum import Enum

    import pandas as pd

    df = pd.DataFrame(
        {
            "text": pd.Series(["a", None, "é"], dtype="string[python]"),
            "label": pd.Categorical(["a", "b", None]),
            "number": pd.Series([1, None, 3], dtype="Int64"),
        }
    )
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", pd.errors.Pandas4Warning)
        frame = df.__dataframe__()

    def fields(name, values):
        for i, value in enumerate(values):
            field = f"{name}[{i}]"
            yield field
            if isinstance(value, Enum):
                yield field + ".name"
                yield field + ".value"

    prefix = "pandas.api.interchange.DataFrame"
    column = prefix + ".get_column()"
    for key in frame.metadata:
        yield f"{prefix}.metadata[{key!r}]"
    for obj in frame.get_columns():
        for attr in dir(obj):
            if not attr.startswith("_"):
                yield column + "." + attr
        for key in obj.metadata:
            yield f"{column}.metadata[{key!r}]"
        yield from fields(column + ".dtype", obj.dtype)
        yield from fields(column + ".describe_null", obj.describe_null)
        if obj.dtype[0].name == "CATEGORICAL":
            for key in obj.describe_categorical:
                yield f"{column}.describe_categorical[{key!r}]"
        for key, pair in obj.get_buffers().items():
            base = f"{column}.get_buffers()[{key!r}]"
            yield base
            if pair is None:
                continue
            yield from fields(base, pair)
            buffer, dtype = pair
            yield from fields(base + "[1]", dtype)
            for attr in dir(buffer):
                if not attr.startswith("_") or attr in {
                    "__dlpack__",
                    "__dlpack_device__",
                }:
                    yield base + "[0]." + attr
            yield from fields(
                base + "[0].__dlpack_device__()", buffer.__dlpack_device__()
            )


def check_public(root=ROOT, minimal=False):
    import pandas as pd

    if (pd.__version__, pd.__git_version__) != (VERSION, TAG):
        raise ValueError("Unexpected release identity")
    index = Index(root)
    failures = set()

    def require(name, public=True):
        record = index.entries.get(name)
        if not record:
            failures.add("missing " + name)
        elif public and record["scope"] not in PUBLIC:
            failures.add("excluded " + name)
        else:
            index.done(record)

    def equal(label, live, saved):
        for name in set(live) ^ set(saved):
            failures.add(label + " " + str(name))

    for key in pd.__all__:
        require("pandas." + key)
    all_modules = dict(discover())
    saved_modules = {
        r["module"]: r["file"] for r in read(root / "release/python-modules.csv")
    }
    equal(
        "wheel module",
        ((name, str(f)) for name, f in all_modules.items()),
        saved_modules.items(),
    )
    imports = {}
    for module in sorted(all_modules):
        file = all_modules[module]
        if (
            "tests" in file.parts
            or file.name == "conftest.py"
            or any(
                part.startswith("_") or part in {"core", "compat"}
                for part in module.split(".")
            )
        ):
            continue
        require(module, False)
        try:
            imports[module] = importlib.import_module(module)
        except ImportError:
            if not minimal or module not in {
                "pandas.io.formats.style",
                "pandas.io.formats.style_render",
            }:
                raise

    # Loading the extension suite imports pandas.conftest as a side effect.
    root_directory = set(dir(pd))
    suite = "pandas.tests.extension.base"
    fixtures = "pandas.tests.extension.conftest"
    if not minimal:
        for name in ("pandas.tests", "pandas.tests.extension", suite, fixtures):
            require(name, name != "pandas.tests")
            imports[name] = importlib.import_module(name)

    def follow_exports(parent, obj, chain):
        for key in getattr(obj, "__all__", ()):
            child = getattr(obj, key)
            if not inspect.ismodule(child) or not child.__name__.startswith("pandas."):
                continue
            name = parent + "." + key
            if (
                name != child.__name__
                and index.api.get(name, {}).get("alias") != child.__name__
            ):
                failures.add("module alias " + name)
            if name not in imports and child not in chain:
                imports[name] = child
                follow_exports(name, child, (*chain, child))

    for name, obj in tuple(imports.items()):
        follow_exports(name, obj, (obj,))

    from dateutil.relativedelta import MO

    required_hooks = {
        "ExtensionArray": (
            "__arrow_array__",
            "__array_priority__",
            "_HANDLED_TYPES",
            "_from_scalars",
            "_cast_pointwise_result",
        ),
        "ExtensionDtype": ("__from_arrow__", "_get_plot_converter"),
    }
    for base, hooks in required_hooks.items():
        for hook in hooks:
            require("pandas.api.extensions." + base + "." + hook)
    required_packages = {
        "pandas.api",
        "pandas.api.indexers",
        "pandas.api.extensions",
        "pandas.api.types",
        "pandas.api.interchange",
        "pandas.api.typing",
        "pandas.api.executors",
        "pandas.api.typing.aliases",
        "pandas.errors",
        "pandas.plotting",
        "pandas.testing",
    }
    exposed = set()
    owners = {}
    for name, obj in imports.items():
        exported = set(getattr(obj, "__all__", ()))
        directory = root_directory if obj is pd else set(dir(obj))
        for attr in sorted(exported | directory):
            if attr not in exported and (
                attr.startswith("_") or attr in {"annotations", "TYPE_CHECKING"}
            ):
                continue
            full = name + "." + attr
            value = getattr(obj, attr)
            strict = (
                attr in exported
                or name == suite
                and inspect.isclass(value)
                or name == fixtures
                and getattr(value, "__module__", "") == fixtures
                or name == "pandas.tseries.holiday"
                and isinstance(value, obj.Holiday)
                or name in required_packages
                and not inspect.ismodule(value)
            )
            require(full, strict)
            if attr in exported:
                exposed.add(full)
            if not strict and index.api.get(full, {}).get("scope") not in PUBLIC:
                continue
            if inspect.isclass(value):
                owners[full] = value
            elif value is not pd.options and (
                type(value).__module__.startswith("pandas.")
                or isinstance(value, type(MO))
            ):
                for leaf in dir(value):
                    if not leaf.startswith("_"):
                        require(full + "." + leaf)
                if callable(value):
                    require(full + ".__call__")
    if not minimal:
        equal(
            "export",
            exposed,
            (r["symbol"] for r in read(root / "interfaces/exports.csv")),
        )
    for candidate in read(root / "release/api-tests.csv"):
        require(candidate["symbol"])
    for row in read(root / "interfaces/inventory.csv"):
        require(row["target"])
        if not row["symbol"].startswith("pandas._"):
            require(row["symbol"])
    for cls in (pd.Index, pd.Series, pd.DataFrame, pd.CategoricalIndex):
        owner = "pandas." + cls.__name__
        for leaf in set(cls._accessors) | {"plot", "list", "struct"}:
            name = owner + "." + leaf
            if (attr := getattr(cls, leaf, None)) is not None and inspect.isclass(attr):
                require(name)
                owners[name] = attr
    for name, obj in [
        ("pandas.NaT", pd.NaT),
        ("pandas.NA", pd.NA),
        ("pandas.IndexSlice", pd.IndexSlice),
        ("pandas.plotting.plot_params", pd.plotting.plot_params),
    ]:
        owners[name] = type(obj)
    conditions = {
        row["contract"]: row["target"]
        for row in read(root / "interfaces/conditions.csv")
    }
    for owner, obj, prefix in (
        ("pandas", pd, "read_"),
        ("pandas.HDFStore", pd.HDFStore, "select"),
    ):
        for name in dir(obj):
            if not name.startswith(prefix):
                continue
            method = getattr(obj, name)
            if not callable(method):
                continue
            parameters = inspect.signature(method).parameters
            for param, value in (("chunksize", "..."), ("iterator", "True")):
                if param in parameters:
                    path = f"{owner}.{name}({param}={value})"
                    require(path)
                    if path not in conditions:
                        failures.add("missing reader type " + path)
                    else:
                        require(conditions[path])
    interchange = set(interchange_paths())
    for path in interchange:
        require(path)
    equal(
        "interchange fields",
        interchange,
        (row["contract"] for row in read(root / "interfaces/interchange.csv")),
    )
    expression = pd.col("column")
    if expression.case_when.__func__ is not pd.api.typing.Expression.case_when:
        failures.add("expression case_when binding")
    require("pandas.qcut(x=Expression)")
    if not isinstance(pd.qcut(expression, 2), pd.api.typing.Expression):
        failures.add("deferred qcut")
    deferred = {
        (r["contract"], r["provider"]) for r in read(root / "interfaces/deferred.csv")
    }
    excluded_accessors = set()
    for name, cls in owners.items():
        if inspect.getattr_static(cls, "__hash__", True) is None and any(
            base.__module__.startswith("pandas.") and "__hash__" in vars(base)
            for base in cls.__mro__
        ):
            slot = name + ".__hash__"
            require(slot)
            if index.api.get(slot, {}).get("availability") != "disabled":
                failures.add("hash behavior " + slot)
        for leaf in dir(cls):
            if leaf.startswith("_"):
                continue
            if leaf in {"mro", "register"} and not any(
                leaf in vars(x) for x in cls.__mro__
            ):
                continue
            # A text accessor can exist on an index subclass that rejects all text.
            strict = not (
                leaf == "str"
                and issubclass(cls, pd.Index)
                and cls not in {pd.Index, pd.CategoricalIndex}
            )
            require(name + "." + leaf, strict)
            if name.split(".")[1] in {"Series", "DataFrame"}:
                path = (name + "." + leaf).split(".", 2)[2]
                expr = expression
                for token in path.split("."):
                    expr = getattr(expr, token)
                full = "pandas.api.typing.Expression." + path
                require(full)
                if (full, name + "." + leaf) not in deferred:
                    failures.add("missing column provider " + name + "." + leaf)
                if (
                    not isinstance(expr, pd.api.typing.Expression)
                    and leaf != "case_when"
                ):
                    failures.add("column lookup " + full)
            if (
                not strict
                and index.api.get(name + "." + leaf, {}).get("scope") not in PUBLIC
            ):
                excluded_accessors.add((name, leaf))
        for base in cls.__mro__:
            if not base.__module__.startswith("pandas"):
                continue
            for leaf in vars(base):
                if (
                    leaf.startswith("__")
                    and leaf.endswith("__")
                    and callable(vars(base)[leaf])
                    and leaf
                    not in {
                        "__init__",
                        "__new__",
                        "__annotate__",
                        "__annotate_func__",
                        "__reduce_cython__",
                        "__setstate_cython__",
                        "__subclasshook__",
                        "__class_getitem__",
                        "__init_subclass__",
                    }
                ):
                    require(name + "." + leaf)
    if not minimal:
        for record in read(root / "interfaces/extension-tests.csv"):
            symbol = record["symbol"]
            require(symbol)
            obj = imports["pandas.tests.extension"]
            for attr in symbol.split(".")[3:]:
                obj = inspect.getattr_static(obj, attr)
            if record["role"] in {
                "test",
                "fixture",
                "required fixture",
                "class fixture",
            }:
                parameters = [
                    key for key in inspect.signature(obj).parameters if key != "self"
                ]
                if parameters != record["parameters"].split():
                    failures.add("extension test signature " + symbol)
            if record["progress"] != symbol:
                owner, key = record["progress"].rsplit(".", 2)[1:]
                if obj is not inspect.getattr_static(
                    getattr(imports[suite], owner), key
                ):
                    failures.add("extension test provider " + symbol)

        from examples.objects import instances
        from examples.results import results

        with instances() as samples:
            for fmt, cls in (
                ("sas7bdat", "pandas.io.sas.sas7bdat.SAS7BDATReader"),
                ("xport", "pandas.io.sas.sas_xport.XportReader"),
            ):
                reader = type(samples[cls])
                for form in ("iterator=True", "chunksize=..."):
                    path = f"pandas.read_sas(format={fmt!r}, {form})"
                    require(path)
                    if (
                        conditions.get(path)
                        != reader.__module__ + "." + reader.__name__
                    ):
                        failures.add("SAS reader type " + path)
            name = "pandas.io.sas.sas_xport.XportReader"
            reader = samples[name]
            for prop, value in (
                ("fields[key]", reader.fields[0]),
                ("file_info", reader.file_info),
                ("member_info", reader.member_info),
            ):
                for field in value:
                    require(f"{name}.{prop}[{field!r}]")
            for name, leaf in sorted(excluded_accessors):
                obj = samples.get(name)
                if obj is None or not len(obj):
                    failures.add("missing accessor example " + name)
                    continue
                for candidate in (obj, obj[:0]):
                    try:
                        getattr(candidate, leaf)
                    except AttributeError:
                        continue
                    failures.add("working accessor excluded " + name + "." + leaf)
            for name, obj in samples.items():
                require(name)
                for leaf in dir(obj):
                    if (
                        not leaf.startswith("_")
                        and inspect.getattr_static(obj, leaf, None) is not None
                    ):
                        require(name + "." + leaf)
            providers = {
                (
                    row["expression"],
                    row["variant"],
                    row["concrete"],
                    row["member"],
                ): row["contract"]
                for row in read(root / "interfaces/intermediates.csv")
            }
            live = set()
            for owner, expr, variant, obj in results(samples):
                require(owner)
                cls = type(obj)
                qualified = cls.__module__ + "." + cls.__qualname__
                for name in dir(obj):
                    if name.startswith("_") and name not in {
                        "__call__",
                        "__getitem__",
                        "__setitem__",
                        "__iter__",
                        "__next__",
                        "__getattr__",
                        "__enter__",
                        "__exit__",
                    }:
                        continue
                    try:
                        raw = inspect.getattr_static(obj, name)
                    except AttributeError:
                        continue
                    if name.startswith("_") and raw is None:
                        continue
                    key = (expr, variant, qualified, name)
                    live.add(key)
                    if key in providers:
                        require(providers[key])
            equal("result member", live, providers)
    from pandas._config import config
    from pandas._libs import parsers
    from pandas._libs.tslibs import dtypes, offsets
    from pandas.core.computation import ops, scope
    from pandas.core.computation.engines import ENGINES
    from pandas.core.computation.expr import PARSERS
    from pandas.core.dtypes.base import _registry
    from pandas.core.groupby import base
    from pandas.io.common import extension_to_compression
    from pandas.io.excel._base import ExcelFile
    from pandas.io.excel._util import _writers
    from pandas.plotting import PlotAccessor

    if not minimal:
        equal(
            "option",
            config._registered_options,
            (r["key"] for r in read(root / "interfaces/options.csv")),
        )
    for key in config._registered_options:
        require("pandas.options." + key)
    trials = read(root / "interfaces/expressions.csv")
    for family, registry in (
        ("arithmetic", ops.ARITH_OPS_SYMS),
        ("boolean", ops.BOOL_OPS_SYMS),
        ("comparison", ops.CMP_OPS_SYMS),
        ("unary", ops.UNARY_OPS_SYMS),
        ("math", ops.MATHOPS),
        ("default name", scope.DEFAULT_GLOBALS),
    ):
        equal(
            "expression " + family,
            (
                (token, parser, engine)
                for token in registry
                for parser in PARSERS
                for engine in ENGINES
            ),
            (
                (r["token"], r["parser"], r["engine"])
                for r in trials
                if r["family"] == family
            ),
        )
    for owner in ("pandas.eval", "pandas.DataFrame.eval", "pandas.DataFrame.query"):
        for field, registry in (("parser", PARSERS), ("engine", ENGINES)):
            for value in registry:
                require(f"{owner}({field}={value!r})")
    forwarded = read(root / "interfaces/forwarded.csv")
    for cls in (pd.Grouper, pd.api.typing.TimeGrouper):
        live = set(inspect.signature(cls.__init__).parameters) - {"self", "kwargs"}
        equal(
            "Grouper argument",
            live,
            (
                r["parameter"]
                for r in forwarded
                if r["provider"] == cls.__name__ + ".__init__"
            ),
        )
    for owner, sample in (
        ("Series", pd.Series([1])),
        ("DataFrame", pd.DataFrame({"x": [1]})),
    ):
        _, _, _, defaults = PlotAccessor._get_call_args(
            "pandas.plotting._matplotlib", sample, (), {}
        )
        names = {
            r["parameter"]
            for r in forwarded
            if r["symbol"] == "pandas." + owner + ".plot"
        }
        equal(
            "plotting arguments",
            set(defaults) | {"kind"} | ({"x", "y"} if owner == "DataFrame" else set()),
            names,
        )
    equal(
        "CSV NA token",
        map(repr, parsers.STR_NA_VALUES),
        (t["value"] for t in index.targets.values() if t["kind"] == "NA token"),
    )
    equal(
        "compression",
        extension_to_compression.items(),
        ((r["suffix"], r["method"]) for r in read(root / "interfaces/compression.csv")),
    )
    equal(
        "extension dtype",
        ("pandas." + obj.__name__ for obj in _registry.dtypes),
        (row["symbol"] for row in read(root / "interfaces/dtypes.csv")),
    )
    for owner, registry in (
        ("ExcelFile", ExcelFile._engines),
        ("ExcelWriter", _writers),
    ):
        for key in registry:
            require(f"pandas.{owner}(engine={key!r})")
    for cls in ("DataFrame", "Series"):
        for kind in PlotAccessor._all_kinds:
            require(f"pandas.{cls}.plot(kind={kind!r})")
            require(f"pandas.api.typing.{cls}GroupBy.plot.{kind}")
        group = "pandas.api.typing." + cls + "GroupBy"
        for op in base.reduction_kernels | base.transformation_kernels:
            if hasattr(getattr(pd.api.typing, cls + "GroupBy"), op):
                require(group + "." + op)
                require(f"{group}.transform({op!r})")
                if op in base.reduction_kernels:
                    require(f"{group}.agg({op!r})")
    for spelling in (
        set(offsets.prefix_mapping)
        | set(offsets._lite_rule_alias)
        | set(dtypes._period_code_map)
        | set(dtypes.OFFSET_TO_PERIOD_FREQSTR)
        | set(dtypes.PERIOD_TO_OFFSET_FREQSTR)
    ):
        for suffix in ("", ", is_period=True"):
            require(f"pandas.tseries.frequencies.to_offset({spelling!r}{suffix})")
    if failures:
        raise ValueError("Coverage mismatch\n" + "\n".join(sorted(failures)[:60]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--minimal",
        action="store_true",
        help="Check namespaces and registries without optional dependencies",
    )
    parser.add_argument("--root", type=Path, default=ROOT, help="Audit tree to verify")
    args = parser.parse_args()
    os.environ["MPLBACKEND"] = "Agg"
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        check_public(args.root, args.minimal)
    print("The live interface scan matches the checklist.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
