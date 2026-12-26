"""Deterministic audit examples with independent expected results and local data."""

from __future__ import annotations

import argparse
import csv
import inspect
import sqlite3
import sys
from contextlib import closing
from datetime import UTC, datetime, timedelta
from io import BytesIO, StringIO
from itertools import product
from statistics import variance

import numpy as np
import pandas as pd

CASES = []


def case(*symbols, optional=False):
    def register(fn):
        CASES.append((fn, optional, symbols))
        return fn

    return register


def check(condition, actual):
    if not condition:
        raise AssertionError(actual)


@case("merge", "DataFrame.merge", "errors.MergeError")
def joins():
    """Compare duplicate and null matches with explicit position pairs."""
    lkeys = [3, None, 3, 7]
    rkeys = [None, 3, 3, 4]
    left = pd.DataFrame({"k": pd.array(lkeys, dtype="Int64"), "l": range(len(lkeys))})
    right = pd.DataFrame({"k": pd.array(rkeys, dtype="Int64"), "r": range(len(rkeys))})
    pairs = [
        (i, j)
        for i, j in product(range(len(lkeys)), range(len(rkeys)))
        if lkeys[i] == rkeys[j]
    ]
    inner = pd.merge(left, right, on="k", how="inner", sort=False)
    check(list(zip(inner.l, inner.r)) == pairs, inner)
    anti = left.merge(right, on="k", how="left_anti")
    check(anti.l.tolist() == [i for i, k in enumerate(lkeys) if k not in rkeys], anti)
    try:
        pd.merge(left, right, on="k", validate="one_to_one")
    except pd.errors.MergeError:
        return
    raise AssertionError("Nonunique keys passed validation")


@case("Series.align", "Series.add", "Series.reindex", "Index.get_indexer_non_unique")
def alignment():
    """Align distinct labels and enumerate repeated and absent matches."""
    left = pd.Series([10, 20], index=["b", "a"], dtype="Int64")
    right = pd.Series([1, 2], index=["c", "b"], dtype="Int64")
    a, b = left.align(right, join="outer")
    check(a.index.tolist() == b.index.tolist() == ["a", "b", "c"], (a, b))
    pd.testing.assert_series_equal(
        left.add(right, fill_value=0),
        pd.Series([20, 12, 1], index=["a", "b", "c"], dtype="Int64"),
    )
    pd.testing.assert_series_equal(
        left.reindex(["b", "c", "b"]),
        pd.Series([10, None, 10], index=["b", "c", "b"], dtype="Int64"),
    )
    matches, missing = pd.Index(["b", "a", "b"]).get_indexer_non_unique(["b", "c", "a"])
    check(
        matches.tolist() == [0, 2, -1, 1] and missing.tolist() == [1],
        (matches, missing),
    )


@case(
    "DataFrame.copy",
    "DataFrame.loc",
    "DataFrame.iloc",
    "DataFrame.__getitem__",
    "Series.to_numpy",
)
def isolated_writes():
    """Check writes through row positions, label alignment and a shared buffer."""
    d = pd.DataFrame({"x": [8, 4, 2]}, index=["p", "q", "r"])
    col = d["x"]
    sibling = d.copy(deep=False)
    d.loc[["p", "r"], "x"] = pd.Series([1, 3], index=["r", "p"])
    sibling.iloc[1, 0] = 7
    check(
        d.x.tolist() == [3, 4, 1]
        and sibling.x.tolist() == [8, 7, 2]
        and col.tolist() == [8, 4, 2],
        (d, sibling, col),
    )
    check(not d.x.to_numpy(copy=False).flags.writeable, d.x)


@case("NA", "arrays.BooleanArray", "Series.__and__", "Series.__or__", "Series.loc")
def nullable():
    """Compare three-valued logic and boolean selection with a truth table."""
    s = pd.Series([True, False, None], dtype="boolean")
    for op, other, values in [
        ("and", False, [False] * 3),
        ("and", True, [True, False, None]),
        ("or", False, [True, False, None]),
        ("or", True, [True] * 3),
    ]:
        result = s & other if op == "and" else s | other
        pd.testing.assert_series_equal(result, pd.Series(values, dtype="boolean"))
    check(s.loc[s].index.tolist() == [0], s.loc[s])


@case(
    "DataFrame.groupby",
    "api.typing.DataFrameGroupBy.sum",
    "api.typing.SeriesGroupBy.transform",
    "Categorical",
)
def groups():
    """Reconstruct sums and row-aligned output with an unused category."""
    frame = pd.DataFrame(
        {
            "k": pd.Categorical(["b", "a", "b", None], categories=["a", "b", "z"]),
            "v": pd.array([5, 1, 2, 4], dtype="Int64"),
        }
    )
    grouped = frame.groupby("k", dropna=False, observed=False)
    total = grouped.sum(min_count=1)
    check(
        total.index[:3].tolist() == ["a", "b", "z"] and pd.isna(total.index[-1]), total
    )
    expected = pd.array([1, 7, None, 4], dtype="Int64")
    pd.testing.assert_extension_array_equal(total["v"].array, expected)
    pd.testing.assert_series_equal(
        grouped["v"].transform("sum"), pd.Series([7, 1, 7, 4], name="v", dtype="Int64")
    )


@case(
    "Series.rolling",
    "api.typing.Rolling.var",
    "api.typing.Rolling.sum",
    "api.indexers.FixedForwardWindowIndexer",
)
def windows():
    """Compare trailing variance and forward sums with direct slices."""
    data = [4, 2, None, 6, 8, 7]
    s = pd.Series(data)
    expected = []
    for i in range(len(data)):
        eligible = [x for x in data[max(0, i - 2) : i + 1] if x is not None]
        expected.append(variance(eligible) if len(eligible) > 1 else np.nan)
    np.testing.assert_allclose(
        s.rolling(3, min_periods=2).var(), expected, rtol=1e-13, atol=0, equal_nan=True
    )
    window = pd.api.indexers.FixedForwardWindowIndexer(window_size=2)
    np.testing.assert_array_equal(
        s.rolling(window, min_periods=1).sum(), [6, 2, 6, 14, 15, 7]
    )


@case(
    "date_range",
    "to_datetime",
    "DatetimeIndex.tz_localize",
    "DatetimeIndex.tz_convert",
    "Series.resample",
    "api.typing.Resampler.sum",
)
def wall_times():
    """Compare both folds of a New York clock and bins that meet at midnight."""
    local = pd.to_datetime(["2024-11-03 01:30"] * 2).tz_localize(
        "America/New_York", ambiguous=[True, False]
    )
    utc = local.tz_convert("UTC").to_pydatetime().tolist()
    base = datetime(2024, 11, 3, 5, 30, tzinfo=UTC)
    check(utc == [base, base + timedelta(hours=1)], utc)
    ticks = pd.date_range("2024-02-28 23:30", periods=4, freq="30min")
    bins = (
        pd.Series([1, 2, 4, 8], index=ticks)
        .resample("1h", closed="left", label="left")
        .sum()
    )
    check(bins.tolist() == [1, 6, 8] and bins.index.hour.tolist() == [23, 0, 1], bins)


@case("cut", "factorize", "Series.value_counts", "Series.cat.codes")
def bin_edges():
    """Reconstruct codes and frequencies at included, excluded and missing edges."""
    s = pd.Series([0, 1, 2, 3, None])
    values, edges = pd.cut(s, [0, 1, 3], include_lowest=False, right=True, retbins=True)
    check(values.cat.codes.tolist() == [-1, 0, 1, 1, -1], values)
    check(edges.tolist() == [0, 1, 3], edges)
    codes, unique = pd.factorize(values)
    check(codes.tolist() == [-1, 0, 1, 1, -1] and len(unique) == 2, (codes, unique))
    check(values.value_counts(sort=False, dropna=False).tolist() == [1, 2, 2], values)


@case(
    "read_csv",
    "DataFrame.to_csv",
    "concat",
    "io.parsers.TextFileReader.get_chunk",
    "DataFrame.to_json",
    "read_json",
)
def text():
    """Preserve embedded separators and newlines across chunks and JSON lines."""
    data = pd.DataFrame({"s": ["x,y", "a\nb", 'a"b'], "n": [3, 5, 7]})
    source = StringIO(data.to_csv(index=False))
    with pd.read_csv(source, chunksize=2) as it:
        pieces = [it.get_chunk(), it.get_chunk()]
    check([len(q) for q in pieces] == [2, 1] and not source.closed, pieces)
    pd.testing.assert_frame_equal(pd.concat(pieces), data)
    encoded = data.to_json(orient="records", lines=True)
    pd.testing.assert_frame_equal(pd.read_json(StringIO(encoded), lines=True), data)


@case("DataFrame.to_sql", "read_sql_query")
def sql():
    """Compare parameterized SQLite selection with a local list of rows."""
    data = pd.DataFrame({"k": [3, 1, 2], "label": ["x", "y", "z"]})
    with closing(sqlite3.connect(":memory:")) as db:
        data.to_sql("data", db, index=False)
        result = pd.read_sql_query(
            "SELECT k, label FROM data WHERE k > ? ORDER BY k", db, params=(1,)
        )
    check(
        list(result.itertuples(index=False, name=None)) == [(2, "z"), (3, "x")], result
    )


@case("get_option", "option_context", "set_option")
def option_restore():
    """Verify restoration on normal and exceptional exit from nested contexts."""
    name = "display.max_rows"
    original = pd.get_option(name)
    with pd.option_context(name, 7):
        try:
            with pd.option_context(name, 11):
                pd.set_option(name, 15)
                check(pd.get_option(name) == 15, pd.get_option(name))
                raise RuntimeError("example")
        except RuntimeError as err:
            if err.args != ("example",):
                raise
        check(pd.get_option(name) == 7, pd.get_option(name))
    check(pd.get_option(name) == original, pd.get_option(name))


@case(
    "DataFrame.to_parquet",
    "read_parquet",
    "DataFrame.to_feather",
    "read_feather",
    "ArrowDtype",
    "Series.list.flatten",
    optional=True,
)
def arrow():
    """Compare validity, column names and nested list order across Arrow formats."""
    import pyarrow as pa

    data = pd.DataFrame(
        {
            "n": pd.array([1, None, 3], dtype="Int64"),
            "text": pd.array(["a", "b", None], dtype="string"),
        }
    )
    for writer, reader in [
        (data.to_parquet, pd.read_parquet),
        (data.to_feather, pd.read_feather),
    ]:
        f = BytesIO()
        writer(f)
        f.seek(0)
        read = reader(f, dtype_backend="pyarrow")
        check(
            pa.Table.from_pandas(read, preserve_index=False).to_pylist()
            == [
                {"n": 1, "text": "a"},
                {"n": None, "text": "b"},
                {"n": 3, "text": None},
            ],
            read,
        )
    lists = pd.Series(
        [[1, 2], None, [], [3]], dtype=pd.ArrowDtype(pa.list_(pa.int64()))
    )
    check(lists.list.flatten().tolist() == [1, 2, 3], lists)


@case("DataFrame.to_excel", "read_excel", "ExcelWriter", "ExcelFile", optional=True)
def excel():
    """Compare named worksheets across independent writers and readers."""
    data = pd.DataFrame({"x": [1, 2], "s": ["a", "b"]})
    file = BytesIO()
    with pd.ExcelWriter(file, engine="xlsxwriter") as writer:
        data.to_excel(writer, index=False, sheet_name="tab")
    for engine in ("openpyxl", "calamine"):
        file.seek(0)
        with pd.ExcelFile(file, engine=engine) as book:
            check(book.sheet_names == ["tab"], book.sheet_names)
            pd.testing.assert_frame_equal(pd.read_excel(book, sheet_name="tab"), data)


@case(
    "DataFrame.style",
    "io.formats.style.Styler.to_html",
    "Series.plot.line",
    optional=True,
)
def rendering():
    """Check table text and plotted coordinates using an in-memory backend."""
    from matplotlib import pyplot as plt

    data = pd.DataFrame({"x": [1, 2], "s": ["<a>", "b"]})
    html = data.style.set_uuid("sample").format(escape="html").to_html()
    check("&lt;a&gt;" in html and 'id="T_sample"' in html, html)
    fig, ax = plt.subplots()
    try:
        data.x.plot.line(ax=ax)
        np.testing.assert_array_equal(ax.lines[0].get_ydata(), [1, 2])
    finally:
        plt.close(fig)


@case(
    "arrays.IntegerArray.__arrow_array__",
    "Int64Dtype.__from_arrow__",
    "arrays.ArrowExtensionArray._cast_pointwise_result",
    "Series.map",
    optional=True,
)
def extension_arrays():
    """Preserve null positions through chunked Arrow conversion and scalar mapping."""
    import pyarrow as pa

    values = [1, None, 3]
    data = pd.array(values, dtype="Int64")
    check(pa.array(data).equals(pa.array(values, type=pa.int64())), data)
    sliced = data[1:].__arrow_array__(type=pa.int32())
    check(sliced.equals(pa.array(values[1:], type=pa.int32())), sliced)
    chunks = pa.chunked_array([[1], [], [None, 3]], type=pa.int64())
    restored = pd.Int64Dtype().__from_arrow__(chunks)
    check(restored.equals(data), restored)
    series = pd.Series(values, dtype="int64[pyarrow]")
    mapped = series.map(lambda value: value + 1, na_action="ignore")
    expected = pd.Series([2, None, 4], dtype=series.dtype)
    pd.testing.assert_series_equal(mapped, expected)


@case(
    "tseries.api.offsets.MonthEnd.rollforward",
    "tseries.holiday.USLaborDay.dates",
    "tseries.holiday.USMemorialDay.dates",
    "tseries.holiday.MO.__call__",
)
def calendar_rules():
    """Check leap month ends and holiday rules for the first and last Monday."""
    from pandas.tseries import api, holiday

    month_end = api.offsets.MonthEnd
    check(month_end is pd.offsets.MonthEnd, month_end)
    actual = month_end().rollforward(pd.Timestamp("2024-02-01"))
    check(actual == pd.Timestamp("2024-02-29"), actual)
    for rule, occurrence, date in (
        (holiday.USLaborDay, 1, "2024-09-02"),
        (holiday.USMemorialDay, -1, "2024-05-27"),
    ):
        check(rule.offset.kwds["weekday"] == holiday.MO(occurrence), rule)
        dates = rule.dates("2024-01-01", "2024-12-31")
        check(list(dates) == [pd.Timestamp(date)], dates)


@case("DataFrame.__hash__", "Series.__hash__", "Index.__hash__")
def hashability():
    """Distinguish hashable labels from the containers that hold them."""
    frame = pd.DataFrame({"x": [2]}, index=["a"])
    check(hash(frame.index[0]) == hash("a"), frame.index)
    for obj in (frame, frame["x"], frame.index):
        try:
            hash(obj)
        except TypeError:
            continue
        raise AssertionError(type(obj))


@case(
    "col",
    "api.typing.Expression.__getattr__",
    "api.typing.Expression.__call__",
    "api.typing.Expression.case_when",
    "DataFrame.select",
    "DataFrame.assign",
    "DataFrame.filter",
    "Series.str.title",
    "Series.dt.year",
    "qcut",
)
def deferred_columns():
    """Evaluate deferred accessors, arguments and repeated labels against explicit results."""
    text = pd.col("name").str.title()
    when = pd.col("date").dt.year
    ranked = pd.qcut(pd.col("value"), 2, labels=False)
    amended = pd.col("value").case_when([(pd.col("value") > 2, pd.col("value") + 1)])
    df = pd.DataFrame(
        {
            "name": ["blue jay", "ibis", "tern"],
            "date": pd.date_range("2023-12-31", periods=3),
            "value": [1, 3, 2],
        }
    )
    result = df.select(title=text, year=when, ranked=ranked, amended=amended)
    expected = pd.DataFrame(
        {
            "title": ["Blue Jay", "Ibis", "Tern"],
            "year": [2023, 2024, 2024],
            "ranked": [0, 1, 0],
            "amended": [1, 4, 2],
        }
    )
    pd.testing.assert_frame_equal(result, expected, check_dtype=False)
    check(df.loc[pd.col("value") > 1, "name"].tolist() == ["ibis", "tern"], df)
    pd.testing.assert_frame_equal(df.filter(pd.col("value") > 1), df.iloc[1:])
    values = df.assign(
        subtotal=pd.col("value").iloc[:2].sum(), adjusted=(pd.col("value") + 1).round(2)
    )
    check(
        values.subtotal.tolist() == [4, 4, 4] and values.adjusted.tolist() == [2, 4, 3],
        values,
    )
    df.loc[0, "name"] = "waxwing"
    check(df.assign(label=text).loc[0, "label"] == "Waxwing", df)
    repeated = pd.DataFrame([[1, 2], [3, 4]], columns=["x", "x"])
    totals = repeated.assign(total=pd.col("x").sum(axis=1))["total"]
    check(totals.tolist() == [3, 7], totals)


@case("io.common.IOHandles.close", "io.parsers.TextFileReader.close", "read_csv")
def reader_handles():
    """Close a reader and its compression wrapper while keeping the supplied stream open."""
    import gzip

    with BytesIO(gzip.compress(b"v\n10\n20\n")) as source:
        with pd.read_csv(source, compression="gzip", iterator=True) as reader:
            handles = reader.handles
            wrapper = handles.handle
            check(reader.get_chunk(1).v.tolist() == [10], reader)
            check(not wrapper.closed, wrapper)
        check(wrapper.closed, wrapper)
        handles.close()
        check(
            not source.closed and gzip.decompress(source.getvalue()) == b"v\n10\n20\n",
            source,
        )


@case("io.pytables.TableIterator.close", "HDFStore.select", "read_hdf", optional=True)
def table_chunks():
    """Recover the selected rows across chunk boundaries and retain the caller's store."""
    from pathlib import Path
    from tempfile import TemporaryDirectory

    df = pd.DataFrame({"v": [7, 8, 9, 10]}, index=[2, 4, 6, 8])
    with (
        TemporaryDirectory() as work,
        pd.HDFStore(
            Path(work) / "items.h5",
            mode="w",
            driver="H5FD_CORE",
            driver_core_backing_store=0,
        ) as store,
    ):
        store.put("items", df, format="table", track_times=False)
        for read in (store.select, lambda key, **kw: pd.read_hdf(store, key=key, **kw)):
            reader = read("items", start=1, iterator=True, chunksize=2)
            try:
                chunks = list(reader)
                check([len(chunk) for chunk in chunks] == [2, 1], chunks)
                pd.testing.assert_frame_equal(pd.concat(chunks), df.iloc[1:])
            finally:
                reader.close()
            check(store.is_open, store)


@case(
    "read_sas",
    "io.sas.sas7bdat.SAS7BDATReader.columns",
    "io.sas.sas_xport.XportReader.fields",
    optional=True,
)
def sas_chunks():
    """Match SAS column metadata and concatenated chunks to the source records."""
    if __package__:
        from .objects import sas7bdat, xport
    else:
        from objects import sas7bdat, xport

    with pd.read_sas(
        sas7bdat(), format="sas7bdat", encoding="ascii", chunksize=2
    ) as reader:
        field = reader.columns[0]
        check((field.name, field.label, field.length) == ("x", "Value", 8), field)
        chunks = list(reader)
        check([len(part) for part in chunks] == [2, 1], chunks)
        pd.testing.assert_frame_equal(
            pd.concat(chunks), pd.DataFrame({"x": [5.0, 7.0, 9.0]})
        )
    with pd.read_sas(
        xport(), format="xport", encoding="ascii", iterator=True
    ) as reader:
        check(
            reader.fields[0]["name"] == b"x" and reader.columns == ["x"], reader.fields
        )
        check(reader.get_chunk(1).x.tolist() == ["a"], reader.columns)
        check(reader.read().x.tolist() == ["b"], reader.columns)


@case(
    *(
        f"{kind}.str.{method}"
        for kind in ("Series", "Index", "CategoricalIndex")
        for method in ("split", "rsplit", "partition", "rpartition", "extract")
    )
)
def expanded_strings():
    """Compare expanded text fields, missing pieces and the index type for unsplit labels."""
    labels = ["a-b", "c"]
    for cls in (pd.Series, pd.Index, pd.CategoricalIndex):
        text = cls(labels).str
        for operation in ("split", "rsplit", "partition", "rpartition"):
            method = getattr(text, operation)
            out = method("-", expand=True)
            expected_type = pd.DataFrame if cls is pd.Series else pd.MultiIndex
            check(isinstance(out, expected_type), out)
            first, second = out.to_numpy().tolist()
            if operation.endswith("split"):
                check(
                    list(first) == ["a", "b"]
                    and second[0] == "c"
                    and pd.isna(second[1]),
                    out,
                )
                single = method("@", expand=True)
                if cls is pd.Series:
                    check(single.shape == (2, 1), single)
                else:
                    pd.testing.assert_index_equal(single, pd.Index(labels))
            else:
                check(
                    list(first) == ["a", "-", "b"]
                    and tuple(second) == getattr("c", operation)("-"),
                    out,
                )
        result = text.extract(r"([a-z])", expand=True)
        check(
            isinstance(result, pd.DataFrame) and result[0].tolist() == ["a", "c"],
            result,
        )


@case("set_eng_float_format", "get_option")
def engineering_notation():
    """Call the installed formatter and verify that the option context restores its predecessor."""
    import warnings

    name = "display.float_format"
    previous = pd.get_option(name)
    with (
        pd.option_context(name, None),
        warnings.catch_warnings(record=True) as captured,
    ):
        warnings.simplefilter("always", pd.errors.Pandas4Warning)
        pd.set_eng_float_format(accuracy=2, use_eng_prefix=True)
        formatter = pd.get_option(name)
        check(
            any(issubclass(w.category, pd.errors.Pandas4Warning) for w in captured),
            captured,
        )
        check(
            formatter(1_000_000) == " 1.00M" and formatter(-0.001) == "-1.00m",
            formatter,
        )
    check(pd.get_option(name) is previous, name)


@case(
    "DataFrame.__dataframe__",
    "api.interchange.DataFrame.get_column",
    "api.interchange.DataFrame.get_column_by_name",
    "api.interchange.DataFrame.metadata",
)
def column_buffers():
    """Compare categorical codes and UTF-8 buffer sizes with the source values."""
    import warnings

    labels = pd.Categorical(["z", "a", None], categories=["z", "a"], ordered=True)
    words = pd.array(["a", "é", None], dtype="string[python]")
    df = pd.DataFrame({"labels": labels, "words": words}, index=[7, 11, 13])
    with warnings.catch_warnings(record=True) as captured:
        warnings.simplefilter("always", pd.errors.Pandas4Warning)
        exchange = df.__dataframe__()
    check(
        any(issubclass(w.category, pd.errors.Pandas4Warning) for w in captured),
        captured,
    )
    pd.testing.assert_index_equal(exchange.metadata["pandas.index"], df.index)
    category = exchange.get_column(0)
    check(
        category.dtype[0].name == "CATEGORICAL" and category.describe_null[1] == -1,
        category.dtype,
    )
    description = category.describe_categorical
    check(
        description["is_ordered"]
        and description["categories"].size() == len(labels.categories),
        description,
    )
    pairs = category.get_buffers()
    code_buffer, code_dtype = pairs["data"]
    check(
        code_dtype[0].name == "INT" and code_buffer.bufsize == labels.codes.nbytes,
        code_dtype,
    )
    check(pairs["offsets"] is None and pairs["validity"] is None, pairs)

    text = exchange.get_column_by_name("words")
    pd.testing.assert_index_equal(text.metadata["pandas.index"], df.index)
    buffers = text.get_buffers()
    data, physical = buffers["data"]
    offsets, offset_type = buffers["offsets"]
    check(text.dtype[0].name == "STRING" and physical[0].name == "UINT", physical)
    check(data.bufsize == len("aé".encode()), data.bufsize)
    check(offsets.bufsize * 8 == (len(words) + 1) * offset_type[1], offset_type)
    check(
        text.null_count == 1 and buffers["validity"][0].bufsize == len(words), buffers
    )
    check(data.__dlpack_device__()[0].name == "CPU", data.__dlpack_device__())


def run(extended):
    for fn, optional, symbols in CASES:
        if optional and not extended:
            continue
        fn()
        for name in symbols:
            yield (
                "pandas." + name,
                fn.__name__,
                "extended" if optional else "core",
                "examples/checks.py#L" + str(inspect.getsourcelines(fn)[1]),
                fn.__doc__,
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--extended",
        action="store_true",
        help="Exercise the optional dependencies in requirements.txt",
    )
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["symbol", "case", "profile", "example", "check"])
    writer.writerows(run(parser.parse_args().extended))
