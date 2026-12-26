"""Extract pandas settings, dtype factories, calendar rules and engine registries."""

from __future__ import annotations

import ast
import warnings
from collections import defaultdict

from .locations import location
from .model import DOCS, clean
from .surface import qualified


def config_sites(c):
    for path in (
        "pandas/_config/dates.py",
        "pandas/_config/display.py",
        "pandas/core/config_init.py",
        "pandas/io/pytables.py",
    ):
        for block in ast.walk(c.info["trees"][path]):
            if not isinstance(block, ast.With):
                continue
            expr = block.items[0].context_expr
            if not isinstance(expr, ast.Call) or not ast.unparse(expr.func).endswith(
                "config_prefix"
            ):
                continue
            prefix = ast.literal_eval(expr.args[0])
            for call in ast.walk(block):
                if isinstance(call, ast.Call) and ast.unparse(call.func).split(".")[
                    -1
                ] in {"register_option", "_register_future_option"}:
                    name = ast.literal_eval(call.args[0])
                    yield prefix + "." + name, location(path, call.lineno)


def options(c):
    from pandas._config import config
    from pandas.core.config_init import _future_option_behaviors

    sites = dict(config_sites(c))
    registry = config._registered_options
    if registry.keys() != sites.keys():
        raise ValueError(("Option registration sites", registry.keys() ^ sites.keys()))
    rows = []
    for name, setting in sorted(registry.items()):
        source = sites[name]
        deprecated = name in config._deprecated_options
        default = clean(repr(setting.defval))
        validator = qualified(setting.validator) if setting.validator else ""
        hook = qualified(setting.cb) if setting.cb else ""
        question = f"Check the default `{default}`, invalid values and restoration on leaving an option context."
        if hook:
            question += " Verify the callback and its side effects."
        if deprecated:
            question += " Capture the deprecation warning and test whether the value still affects behavior."
        key = "pandas.options." + name
        rows.append((key, name, default, validator, hook, deprecated, source))
        c.target(
            key,
            "pandas.options",
            "option",
            "options",
            name.split(".")[0],
            question,
            parameter=name,
            value=default,
            source=source,
            reference=DOCS + "user_guide/options.html",
            evidence="registry",
        )
    c.csv(
        "interfaces/options.csv",
        "contract key default validator callback deprecated source",
        rows,
    )
    c.csv(
        "interfaces/future.csv",
        "key profile value",
        (
            (name, label, repr(value))
            for name, profiles in _future_option_behaviors.items()
            for label, value in profiles.items()
        ),
    )
    return _future_option_behaviors


def environment(c, future):
    rows = []
    for path, tree in c.info["trees"].items():
        for n in ast.walk(tree):
            if (
                not isinstance(n, ast.Call)
                or not n.args
                or not isinstance(n.func, ast.Attribute)
            ):
                continue
            if n.func.attr not in {"getenv", "get"} or ast.unparse(n.func) not in {
                "os.getenv",
                "os.environ.get",
            }:
                continue
            if isinstance(n.args[0], ast.Constant):
                names = [n.args[0].value]
            elif isinstance(
                n.args[0], ast.JoinedStr
            ) and "PANDAS_FUTURE_" in ast.unparse(n.args[0]):
                names = ["PANDAS_FUTURE_" + key.upper() for key in future]
            else:
                raise ValueError(path)
            for name in names:
                rows.append((name, location(path, n.lineno)))
    heads = {}
    for name, source in sorted(rows):
        heads.setdefault(name, source)
    for name, source in heads.items():
        owner = "pandas"
        if name in {"DISPLAY", "WAYLAND_DISPLAY"}:
            owner = "pandas.read_clipboard"
        elif name in {"LANG", "LC_ALL"}:
            owner = "pandas.show_versions"
        c.target(
            name,
            owner,
            "environment",
            "environment",
            "Process settings",
            "Compare fresh processes with the variable absent, present and malformed. Record when pandas reads it.",
            source=source,
            parameter=name,
            evidence="environment read",
        )
    c.csv("interfaces/environment.csv", "variable source", rows)
    c.target(
        "strict_c_sanitize",
        "pandas",
        "build option",
        "environment",
        "Meson",
        "Inspect the compiler flags for handwritten native code and for Cython output under undefined behavior sanitization.",
        source="meson.options#L1",
        evidence="Meson",
    )
    c.target(
        "pandas_plotting_backends.matplotlib",
        "pandas.plotting",
        "entry point",
        "environment",
        "Wheel entry points",
        "Resolve the registered plotting backend on a fresh import. Exercise discovery with and without Matplotlib.",
        value="pandas:plotting._matplotlib",
        evidence="wheel metadata",
    )


def frequencies(c):
    from pandas._libs.tslibs import dtypes, offsets
    from pandas.tseries.frequencies import to_offset

    registry = defaultdict(set)
    for label, items in [
        ("prefix", offsets.prefix_mapping),
        ("alias", offsets._lite_rule_alias),
        ("alias target", offsets._lite_rule_alias.values()),
        ("period", dtypes._period_code_map),
        ("offset to period", dtypes.OFFSET_TO_PERIOD_FREQSTR),
        ("period to offset", dtypes.PERIOD_TO_OFFSET_FREQSTR),
        ("deprecated", offsets.deprec_to_valid_alias),
        (
            "sample",
            [
                "WOM-1MON",
                "LWOM-FRI",
                "RE-N-DEC-SAT",
                "REQ-N-DEC-SAT-1",
                "2h30min",
                "-2D",
                "0D",
                "ME",
                "M",
                "W",
                "Q",
                "Y",
            ],
        ),
    ]:
        for value in items:
            registry[value].add(label)
    owner = "pandas.tseries.frequencies.to_offset"
    rows = []
    for freq, origins in sorted(registry.items()):
        for period in (False, True):
            with warnings.catch_warnings(record=True) as seen:
                warnings.simplefilter("always")
                symbol = ""
                try:
                    obj = to_offset(freq, is_period=period)
                    symbol = "pandas.tseries.offsets." + type(obj).__name__
                    if symbol not in c.entries:
                        raise ValueError("Unmapped offset type " + symbol)
                    outcome = obj.freqstr
                    accepted = True
                except ValueError as err:
                    if str(err).startswith("Unmapped"):
                        raise
                    outcome = type(err).__name__
                    accepted = False
            warning = " ".join(sorted({w.category.__name__ for w in seen}))
            mode = "Period rules" if period else "Offset rules"
            suffix = ", is_period=True" if period else ""
            key = f"{owner}({freq!r}{suffix})"
            question = (
                f"Check the parsed rule `{outcome}`, multiplier and boundary dates. Compare the inverse shift on and off the boundary."
                if accepted
                else "Verify the rejected spelling, any suggested replacement and the matching period or offset form."
            )
            c.target(
                key,
                owner,
                "frequency",
                "frequencies",
                mode,
                question,
                parameter="freq",
                value=repr(freq),
                target=symbol,
                evidence="parser trial",
            )
            rows.append(
                (
                    owner,
                    key,
                    freq,
                    period,
                    " ".join(sorted(origins)),
                    outcome,
                    symbol,
                    warning,
                )
            )
    c.csv(
        "interfaces/frequencies.csv",
        "symbol contract frequency period origin outcome target warning",
        rows,
    )


def dtypes(c):
    import pandas as pd
    from pandas.core.dtypes.base import _registry

    spellings = {
        "ArrowDtype": [
            "int64[pyarrow]",
            "double[pyarrow]",
            "timestamp[ns][pyarrow]",
            "bool[pyarrow]",
        ],
        "DatetimeTZDtype": ["datetime64[ns, UTC]", "datetime64[us, Europe/Paris]"],
        "PeriodDtype": ["period[M]", "period[Q-DEC]"],
        "IntervalDtype": ["interval", "interval[int64]", "interval[float64, right]"],
        "SparseDtype": ["Sparse[int64]", "Sparse[float64]"],
        "StringDtype": ["str", "string", "string[python]", "string[pyarrow]"],
    }
    rows = []
    for cls in _registry.dtypes:
        owner = "pandas." + cls.__name__
        for value in spellings.get(cls.__name__, [cls.name]):
            with warnings.catch_warnings(record=True) as notices:
                warnings.simplefilter("always")
                obj = pd.api.types.pandas_dtype(value)
                provider = obj.construct_array_type()
                arr = qualified(provider)
                if not isinstance(obj, cls):
                    raise TypeError((value, cls, obj))
                warning = " ".join(sorted({w.category.__name__ for w in notices}))
            contract = f"pandas.api.types.pandas_dtype({value!r})"
            c.target(
                contract,
                "pandas.api.types.pandas_dtype",
                "dtype",
                "dtypes",
                owner,
                "Check parsing, equality, the missing scalar and the array type selected by the dtype. Round trip through an empty and a masked array.",
                value=repr(value),
                parameter="dtype",
                target=owner,
                source=c[owner].source,
                evidence="dtype registry",
            )
            rows.append(
                (
                    owner,
                    contract,
                    value,
                    clean(repr(obj)),
                    clean(repr(obj.na_value)),
                    arr,
                    warning,
                )
            )
    c.csv(
        "interfaces/dtypes.csv",
        "symbol contract spelling dtype missing array warning",
        rows,
    )


def dispatch(c):
    from pandas.core.groupby import base
    from pandas.io.common import extension_to_compression
    from pandas.io.excel._base import ExcelFile
    from pandas.io.excel._util import _writers
    from pandas.plotting import PlotAccessor

    groups = []
    for typ in ("SeriesGroupBy", "DataFrameGroupBy"):
        prefix = "pandas.api.typing." + typ
        for label in (
            "reduction_kernels",
            "transformation_kernels",
            "cythonized_kernels",
            "groupby_other_methods",
        ):
            for name in sorted(getattr(base, label)):
                sym = prefix + "." + name
                groups.append((prefix, name, label, sym if sym in c.entries else ""))
        for verb in ("agg", "transform"):
            owner = prefix + "." + verb
            items = (
                base.reduction_kernels
                if verb == "agg"
                else base.reduction_kernels | base.transformation_kernels
            )
            for name in sorted(items):
                target = prefix + "." + name
                if target not in c.entries:
                    continue
                c.target(
                    f"{owner}({name!r})",
                    owner,
                    "group operation",
                    "groupby",
                    typ + "." + verb,
                    "Compare string dispatch with the named method on shuffled keys, an empty category and missing data. Check row alignment and result dtype.",
                    parameter="func",
                    value=repr(name),
                    target=target,
                    evidence="group registry",
                )
    c.csv("interfaces/groupby.csv", "owner name registry symbol", groups)
    for name in ("pandas.Series.plot", "pandas.DataFrame.plot"):
        for method in PlotAccessor._all_kinds:
            c.info["choices"][name, "kind", repr(method)].add("plot registry")
    for owner, engines in [
        ("pandas.read_excel", ExcelFile._engines),
        ("pandas.ExcelFile", ExcelFile._engines),
        ("pandas.ExcelWriter", _writers),
        ("pandas.DataFrame.to_excel", _writers),
    ]:
        for engine in engines:
            c.info["choices"][owner, "engine", repr(engine)].add("Excel registry")
    c.csv(
        "interfaces/engines.csv",
        "symbol engine provider",
        (
            (owner, key, qualified(provider))
            for owner, registry in [
                ("pandas.ExcelFile", ExcelFile._engines),
                ("pandas.ExcelWriter", _writers),
            ]
            for key, provider in registry.items()
        ),
    )
    for suffix, method in extension_to_compression.items():
        c.target(
            f"pandas.read_csv(path='data{suffix}')",
            "pandas.read_csv",
            "suffix",
            "compression",
            "Path inference",
            "Compare inferred compression with the explicit method, a file handle and incorrectly labelled data. Check archive member selection.",
            parameter="compression",
            value=method,
            source=location("pandas/io/common.py", 531),
            evidence="suffix registry",
        )
    c.csv(
        "interfaces/compression.csv", "suffix method", extension_to_compression.items()
    )


def collect(c):
    environment(c, options(c))
    frequencies(c)
    dtypes(c)
    dispatch(c)
