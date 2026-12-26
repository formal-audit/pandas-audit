"""Exercise documented selectors on small fixtures and report the observed branch."""

from __future__ import annotations

import csv
import inspect
import sys
import warnings
from io import BytesIO, StringIO

import numpy as np
import pandas as pd


def shape(obj):
    if isinstance(obj, pd.DataFrame):
        return f"DataFrame{obj.shape} " + ", ".join(map(str, obj.dtypes))
    if isinstance(obj, (pd.Series, pd.Index)):
        return f"{type(obj).__name__}{obj.shape} {obj.dtype}"
    if isinstance(obj, tuple):
        return "tuple(" + ", ".join(shape(x) for x in obj) + ")"
    if isinstance(obj, np.ndarray):
        return f"ndarray{obj.shape} {obj.dtype}"
    return type(obj).__name__


def trial(symbol, parameter, options, context, call):
    for value in options:
        with warnings.catch_warnings(record=True) as observed:
            warnings.simplefilter("always")
            try:
                result = call(value)
            except (ValueError, TypeError, ImportError, NotImplementedError) as exc:
                outcome = "exception"
                result_type = type(exc).__name__
            else:
                outcome = "returned"
                result_type = shape(result)
        notices = ", ".join(sorted({w.category.__name__ for w in observed}))
        owner = "pandas." + symbol
        key = f"{owner}({parameter}={value!r})"
        source = "examples/trials.py#L" + str(inspect.getsourcelines(call)[1])
        yield (
            owner,
            key,
            parameter,
            repr(value),
            context,
            outcome,
            result_type,
            notices,
            source,
        )


def run():
    csv_bytes = b"id,text\n1,a\n2,b\n"
    for extra, label in [
        ({}, "CSV"),
        ({"nrows": 1}, "CSV with nrows=1"),
        ({"skipfooter": 1}, "CSV with skipfooter=1"),
    ]:
        yield from trial(
            "read_csv",
            "engine",
            [None, "c", "python", "pyarrow", "python-fwf"],
            label,
            lambda v, extra=extra: pd.read_csv(BytesIO(csv_bytes), engine=v, **extra),
        )
    writer = pd.DataFrame({"n": [1, None, 2]})
    buffer = BytesIO()
    writer.to_parquet(buffer, engine="pyarrow")
    readers = {
        "read_csv": lambda v: pd.read_csv(BytesIO(csv_bytes), dtype_backend=v),
        "read_json": lambda v: pd.read_json(
            StringIO('[{"n":1},{"n":null}]'), dtype_backend=v
        ),
        "read_parquet": lambda v: pd.read_parquet(
            BytesIO(buffer.getvalue()), dtype_backend=v
        ),
    }
    for symbol in ("read_csv", "read_json", "read_parquet"):
        yield from trial(
            symbol,
            "dtype_backend",
            ["numpy_nullable", "pyarrow"],
            "in-memory source",
            readers[symbol],
        )
    for data, lines in [
        (b'{"id":1}\n{"id":2}\n', True),
        (b'[{"id":1},{"id":2}]', False),
    ]:
        yield from trial(
            "read_json",
            "engine",
            ["ujson", "pyarrow"],
            f"JSON with lines={lines}",
            lambda v, data=data, lines=lines: pd.read_json(
                BytesIO(data), engine=v, lines=lines
            ),
        )
    yield from trial(
        "read_parquet",
        "engine",
        ["auto", "pyarrow", "fastparquet"],
        "Arrow-written Parquet",
        lambda v: pd.read_parquet(BytesIO(buffer.getvalue()), engine=v),
    )
    left = pd.DataFrame({"k": [1, 1, 2], "v": [2, 3, 4]})
    right = pd.DataFrame({"k": [1, 3], "w": [4, 5]})
    yield from trial(
        "merge",
        "how",
        ["left", "right", "outer", "inner", "cross", "left_anti", "right_anti"],
        "repeated left key",
        lambda v: pd.merge(left, right, how=v),
    )
    yield from trial(
        "merge",
        "validate",
        [
            "1:1",
            "1:m",
            "m:1",
            "m:m",
            "one_to_one",
            "one_to_many",
            "many_to_one",
            "many_to_many",
        ],
        "repeated left key",
        lambda v: pd.merge(left, right, on="k", validate=v),
    )
    yield from trial(
        "merge_asof",
        "direction",
        ["backward", "forward", "nearest"],
        "sorted keys and a midpoint",
        lambda v: pd.merge_asof(left, right, on="k", direction=v),
    )
    s = pd.Series([1.0, 2.0, np.nan, 4.0, 5.0, 6.0])
    methods = [
        "linear",
        "time",
        "index",
        "values",
        "nearest",
        "zero",
        "slinear",
        "quadratic",
        "cubic",
        "barycentric",
        "polynomial",
        "krogh",
        "piecewise_polynomial",
        "spline",
        "pchip",
        "akima",
        "cubicspline",
        "from_derivatives",
    ]
    yield from trial(
        "Series.interpolate",
        "method",
        methods,
        "RangeIndex and no order",
        lambda v: s.interpolate(method=v),
    )
    yield from trial(
        "Series.interpolate",
        "method",
        ["polynomial", "spline"],
        "RangeIndex with order=2",
        lambda v: s.interpolate(method=v, order=2),
    )
    timed = s.set_axis(pd.date_range("2024-03-01", periods=len(s)))
    yield from trial(
        "Series.interpolate",
        "method",
        ["time"],
        "DatetimeIndex",
        lambda v: timed.interpolate(method=v),
    )
    yield from trial(
        "Series.rolling",
        "closed",
        ["left", "right", "both", "neither", None],
        "window=2 then sum",
        lambda v: s.rolling(2, closed=v).sum(),
    )
    yield from trial(
        "cut",
        "retbins",
        [False, True],
        "integer bin count",
        lambda v: pd.cut(s, 3, retbins=v),
    )
    for expr in [r"([a-z])", r"([a-z])([0-9])"]:
        yield from trial(
            "Series.str.extract",
            "expand",
            [False, True],
            expr,
            lambda v, expr=expr: pd.Series(
                ["a2", "b", None], dtype="string"
            ).str.extract(expr, expand=v),
        )


def tokens():
    from pandas._libs.parsers import STR_NA_VALUES

    for token in sorted(STR_NA_VALUES):
        for engine in ("c", "python", "pyarrow"):
            for keep in (True, False):
                payload = ('i,text\n1,"' + token + '"\n2,ok\n').encode()
                value = pd.read_csv(
                    BytesIO(payload), engine=engine, keep_default_na=keep
                ).iat[0, 1]
                yield (token, engine, keep, bool(pd.isna(value)), repr(value))


if __name__ == "__main__":
    output = csv.writer(sys.stdout, lineterminator="\n")
    output.writerow(
        [
            "symbol",
            "contract",
            "parameter",
            "value",
            "fixture",
            "outcome",
            "result",
            "warnings",
            "example",
        ]
    )
    output.writerows(run())
