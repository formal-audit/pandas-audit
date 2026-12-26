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
    imports["pandas.offsets"] = pd.offsets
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
        for attr in sorted(exported | set(dir(obj))):
            if attr not in exported and (
                attr.startswith("_") or attr in {"annotations", "TYPE_CHECKING"}
            ):
                continue
            full = name + "." + attr
            value = getattr(obj, attr)
            strict = (
                attr in exported
                or name in required_packages
                and not inspect.ismodule(value)
            )
            require(full, strict)
            if attr in exported:
                exposed.add(full)
            if inspect.isclass(value) and (
                strict or index.api.get(full, {}).get("scope") in PUBLIC
            ):
                owners[full] = value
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
    for name, cls in owners.items():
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
                and name.endswith("Index")
                and name not in {"pandas.Index", "pandas.CategoricalIndex"}
            )
            require(name + "." + leaf, strict)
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
        from examples.objects import instances
        from examples.results import results

        with instances() as samples:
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
