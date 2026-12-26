"""Pandas objects obtained by calling or indexing another public interface."""

from __future__ import annotations

import warnings

import pandas as pd
import pyarrow as pa


def sql_backends(df, samples):
    """Inspect the database object on the table passed to an insertion callback."""
    import sqlalchemy as sa

    owner = "pandas.io.sql.SQLTable.pd_sql"
    yield owner, owner, "sqlite3", samples["pandas.io.sql.SQLTable"].pd_sql
    captured = []

    def observe(table, conn, keys, data_iter):
        captured.append(table.pd_sql)
        return sum(1 for _ in data_iter)

    engine = sa.create_engine("sqlite:///:memory:")
    try:
        with engine.begin() as conn:
            df.to_sql("items", conn, index=False, method=observe)
            yield owner, owner, "SQLAlchemy", captured[0]
    finally:
        engine.dispose()


def results(samples):
    """Yield the producing interface, expression, input variant and live object."""
    df = samples["pandas.DataFrame"]
    s = samples["pandas.Series"]
    dates = samples["pandas.DatetimeIndex"]
    for name, obj in (("pandas.DataFrame", df), ("pandas.Series", s)):
        for selector in ("loc", "iloc", "at", "iat"):
            owner = name + "." + selector
            yield owner, owner, "indexer", getattr(obj, selector)
        group = "pandas.api.typing." + name.split(".")[-1] + "GroupBy"
        for attr in ("nth", "plot"):
            owner = group + "." + attr
            yield owner, owner, "group selection", getattr(samples[group], attr)
        owner = "pandas.api.typing.ExponentialMovingWindow.online"
        yield owner, owner + "()", name, obj.ewm(alpha=0.5).online()
    owner = "pandas.api.typing.ExponentialMovingWindowGroupBy.online"
    yield owner, owner + "()", "grouped", df.groupby("key").ewm(alpha=0.5).online()
    owner = "pandas.Series.dt"
    for data in (
        dates,
        dates.tz_localize("UTC"),
        dates - dates[0],
        dates.to_period("D"),
    ):
        yield owner, owner, str(data.dtype), pd.Series(data).dt
    for dtype in (pa.timestamp("us"), pa.duration("us"), pa.date32()):
        data = pd.Series([None], dtype=pd.ArrowDtype(dtype))
        yield owner, owner, str(data.dtype), data.dt
    for storage in ("python", "pyarrow"):
        dtype = pd.StringDtype(storage=storage)
        for name, container in (("Series", pd.Series), ("Index", pd.Index)):
            owner = "pandas." + name + ".str"
            yield owner, owner, storage, container(["a", None], dtype=dtype).str
    for name, obj in (
        ("Series", pd.Series(["a", None], dtype="category")),
        ("CategoricalIndex", samples["pandas.CategoricalIndex"]),
    ):
        owner = "pandas." + name + ".str"
        yield owner, owner, "category", obj.str
    for kind in ("integer", "block"):
        owner = "pandas.arrays.SparseArray.sp_index"
        yield (
            owner,
            owner,
            kind,
            pd.arrays.SparseArray([0, 1, 1, 0], kind=kind).sp_index,
        )
    owner = "pandas.arrays.NumpyExtensionArray.dtype"
    yield owner, owner, "numpy", samples["pandas.arrays.NumpyExtensionArray"].dtype
    owner = "pandas.Index.groupby"
    yield (
        owner,
        owner + "()",
        "grouped index",
        samples["pandas.Index"].groupby(["x", "y"]),
    )
    with pd.option_context("display.float_format", None), warnings.catch_warnings():
        warnings.simplefilter("ignore", pd.errors.Pandas4Warning)
        pd.set_eng_float_format(accuracy=2, use_eng_prefix=True)
        yield (
            "pandas.set_eng_float_format",
            "pandas.options.display.float_format",
            "engineering notation",
            pd.get_option("display.float_format"),
        )
    owner = "pandas.io.common.IOHandles.handle"
    yield (
        owner,
        owner,
        "text input to CSV",
        samples["pandas.io.common.IOHandles"].handle,
    )
    reader = "pandas.io.sas.sas7bdat.SAS7BDATReader"
    owner = reader + ".columns"
    yield owner, owner + "[key]", "sas7bdat", samples[reader].columns[0]
    yield from sql_backends(df, samples)
    owner = "pandas.api.typing.JsonReader.dtype_backend"
    yield owner, owner, "omitted", samples["pandas.api.typing.JsonReader"].dtype_backend
    store = samples["pandas.HDFStore"]
    owner = "pandas.HDFStore.get_storer"
    for mode in ("fixed", "table"):
        for key, data in (("frame", df[["value"]]), ("series", s)):
            label = key + "_" + mode
            store.put(label, data, format=mode, track_times=False)
            yield owner, owner + "()", label, store.get_storer(label)
    for owner, stream in (
        ("pandas.read_hdf", pd.read_hdf(store, key="frame_table", iterator=True)),
        ("pandas.HDFStore.select", store.select("frame_table", iterator=True)),
        (
            "pandas.HDFStore.select_as_multiple",
            store.select_as_multiple(["frame_table", "series_table"], iterator=True),
        ),
    ):
        try:
            yield owner, owner + "(iterator=True)", "table", stream
        finally:
            stream.close()


if __name__ == "__main__":
    from objects import instances

    with instances() as fixtures:
        for _, expr, variant, result in results(fixtures):
            print(expr, variant, type(result).__name__)
