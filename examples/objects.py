"""Small instances for inspecting public members without external files."""

import sqlite3
import struct
import warnings
from contextlib import ExitStack, closing, contextmanager
from io import BytesIO, StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import pandas as pd
import pandas.tseries.holiday
import pyarrow as pa
from pandas.util.version import Version


def xport():
    """In-memory XPORT cards for inspecting the reader of a character column."""
    from pandas.io.sas import sas_xport as fmt

    stamp = "01JAN00:00:00:00"
    headers = [
        fmt._correct_line1,
        "SAS     SAS     SASLIB".ljust(64) + stamp,
        stamp,
        fmt._correct_header1 + "140  ",
        fmt._correct_header2,
        "SAS     SAMPLE  SASDATA".ljust(64) + stamp,
        stamp,
        "HEADER RECORD*******NAMESTR HEADER RECORD!!!!!!!0000000001",
    ]
    cards = b"".join(h.ljust(80).encode("ascii") for h in headers)
    field = struct.pack(
        ">hhhh8s40s8shhh2s8shhl52s",
        2,
        0,
        8,
        1,
        b"x       ",
        b"",
        b"",
        0,
        0,
        0,
        b"",
        b"",
        0,
        0,
        0,
        b"",
    )
    return BytesIO(
        cards
        + field.ljust(160)
        + fmt._correct_obs_header.encode("ascii")
        + b"a       b".ljust(80)
    )


def sas7bdat():
    """An uncompressed little-endian SAS table with a numeric field named x."""
    from pandas.io.sas import sas_constants as fmt

    header, meta, data = bytearray(1024), bytearray(4096), bytearray(4096)
    header[: len(fmt.magic)] = fmt.magic
    header[fmt.endianness_offset] = 1
    header[fmt.encoding_offset] = 28  # ASCII
    struct.pack_into("<III", header, fmt.header_size_offset, len(header), len(meta), 2)

    # The metadata page describes the row layout, column name and numeric format.
    signatures = {
        kind: token
        for token, kind in reversed(fmt.subheader_signature_to_index.items())
        if len(token) == 4
    }
    blocks = []

    def block(kind, size):
        record = bytearray(size)
        record[:4] = signatures[kind]
        blocks.append(record)
        return record

    rows = block(fmt.SASIndex.row_size_index, 480)
    struct.pack_into("<II", rows, 4 * fmt.row_length_offset_multiplier, 8, 3)
    struct.pack_into("<I", rows, 4 * fmt.col_count_p1_multiplier, 1)
    struct.pack_into("<I", block(fmt.SASIndex.column_size_index, 12), 4, 1)
    text = block(fmt.SASIndex.column_text_index, 64)
    struct.pack_into("<H", text, 4, 52)
    text[36:42] = b"xValue"
    names = block(fmt.SASIndex.column_name_index, 28)
    struct.pack_into("<HHH", names, 12, 0, 32, 1)
    attrs = block(fmt.SASIndex.column_attributes_index, 32)
    struct.pack_into("<II2xB", attrs, 12, 0, 8, 1)
    label = block(fmt.SASIndex.format_and_label_index, 52)
    struct.pack_into("<HHH", label, 40, 0, 33, 5)

    page = fmt.page_bit_offset_x86
    payload = page + fmt.subheader_pointers_offset
    struct.pack_into("<HHH", meta, page, fmt.page_meta_type, len(blocks), len(blocks))
    pos = len(meta)
    for i, record in enumerate(blocks):
        pos -= len(record)
        meta[pos : pos + len(record)] = record
        pointer = payload + i * fmt.subheader_pointer_length_x86
        struct.pack_into("<II", meta, pointer, pos, len(record))
    struct.pack_into("<HHH", data, page, fmt.page_data_type, 3, 0)
    struct.pack_into("<ddd", data, payload, 5.0, 7.0, 9.0)
    return BytesIO(header + meta + data)


@contextmanager
def instances():
    """Keep readers alive during inspection and close them on exit."""
    with ExitStack() as stack:
        df = pd.DataFrame({"key": ["a", "a", "b"], "value": [2.0, 5.0, 7.0]})
        s = df["value"]
        dates = pd.date_range("2024-02-28", periods=3)
        dt = pd.Series(dates)
        timed = s.set_axis(dates)
        cat = pd.Series(["a", None], dtype="category")
        sparse = s.astype(pd.SparseDtype(float, 0))
        words = pd.Series(["a", None], dtype="string")
        lists = pd.Series([[2, 3], None], dtype=pd.ArrowDtype(pa.list_(pa.int64())))
        structs = pd.Series(
            [{"a": 1}, None], dtype=pd.ArrowDtype(pa.struct([("a", pa.int32())]))
        )
        fh = BytesIO()
        with pd.ExcelWriter(fh, engine="openpyxl") as writer:
            df.to_excel(writer, index=False)
        workbook = stack.enter_context(pd.ExcelFile(fh, engine="openpyxl"))
        text = stack.enter_context(pd.read_csv(StringIO("v\n1\n2\n"), chunksize=1))
        json = stack.enter_context(
            pd.read_json(StringIO('{"v":1}\n'), lines=True, chunksize=1)
        )
        work = stack.enter_context(TemporaryDirectory())

        def memory_store(name):
            return stack.enter_context(
                pd.HDFStore(
                    Path(work) / name,
                    mode="w",
                    driver="H5FD_CORE",
                    driver_core_backing_store=0,
                )
            )

        hdf = memory_store("sample.h5")
        streamed = memory_store("reader.h5")
        streamed.put("stream", df[["value"]], format="table", track_times=False)
        iterator = streamed.select("stream", iterator=True, chunksize=2)
        stack.callback(iterator.close)
        stata = BytesIO()
        df.to_stata(stata, write_index=False)
        stata.seek(0)
        stata_reader = stack.enter_context(pd.read_stata(stata, iterator=True))
        sas = stack.enter_context(
            pd.read_sas(xport(), format="xport", encoding="ascii", iterator=True)
        )
        dataset = stack.enter_context(
            pd.read_sas(sas7bdat(), format="sas7bdat", encoding="ascii", chunksize=2)
        )
        excel = stack.enter_context(pd.ExcelWriter(BytesIO(), engine="xlsxwriter"))
        df.to_excel(excel, index=False)
        db = stack.enter_context(closing(sqlite3.connect(":memory:")))
        tables = []

        def sql_callback(table, conn, keys, rows):
            tables.append(table)
            return sum(1 for _ in rows)

        df.to_sql("items", db, index=False, method=sql_callback)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", pd.errors.Pandas4Warning)
            exchanged = df.__dataframe__()
        period = s.set_axis(dates.to_period("D"))
        return_objects = {
            "ExcelWriter": excel,
            "HDFStore": hdf,
            "io.pytables.TableIterator": iterator,
            "io.common.IOHandles": text.handles,
            "io.sql.SQLTable": tables[0],
            "io.stata.StataWriter": pd.io.stata.StataWriter(
                BytesIO(), df, write_index=False
            ),
            "api.typing.StataReader": stata_reader,
            "api.typing.SASReader": sas,
            "io.sas.sas_xport.XportReader": sas,
            "io.sas.sas7bdat.SAS7BDATReader": dataset,
            "api.typing.TimeGrouper": pd.Grouper(freq="D"),
            "api.typing.PeriodIndexResamplerGroupBy": period.groupby(
                [0, 0, 1]
            ).resample("2D"),
            "api.extensions.ExtensionScalarOpsMixin": pd.api.extensions.ExtensionScalarOpsMixin(),
            "api.interchange.DataFrame": exchanged,
            "tseries.holiday.USFederalHolidayCalendar": pd.tseries.holiday.USFederalHolidayCalendar(),
            "plotting.PlotAccessor": df.plot,
            "util.version.Version": Version(pd.__version__),
            "DataFrame": df,
            "Series": s,
            "Series.str": words.str,
            "Series.dt": dt.dt,
            "Series.cat": cat.cat,
            "Series.list": lists.list,
            "Series.struct": structs.struct,
            "Series.sparse": sparse.sparse,
            "Series.plot": s.plot,
            "DataFrame.sparse": sparse.to_frame().sparse,
            "DataFrame.plot": df.plot,
            "Index": pd.Index(["a", "b"]),
            "Index.str": pd.Index(["a", "b"]).str,
            "RangeIndex": df.index,
            "DatetimeIndex": dates,
            "PeriodIndex": dates.to_period("D"),
            "CategoricalIndex": pd.CategoricalIndex(cat),
            "IntervalIndex": pd.interval_range(0, 2),
            "TimedeltaIndex": dates - dates[0],
            "MultiIndex": pd.MultiIndex.from_product([["a", "b"], [1, 2]]),
            "Interval": pd.Interval(1, 2),
            "Period": dates[0].to_period("D"),
            "Timestamp": dates[0],
            "Timedelta": dates[1] - dates[0],
            "Categorical": cat.array,
            "CategoricalDtype": cat.dtype,
            "ArrowDtype": lists.dtype,
            "StringDtype": words.dtype,
            "SparseDtype": sparse.dtype,
            "IntervalDtype": pd.IntervalDtype("int64", "right"),
            "PeriodDtype": pd.PeriodDtype("M"),
            "DatetimeTZDtype": pd.DatetimeTZDtype("ns", "UTC"),
            "BooleanDtype": pd.BooleanDtype(),
            "Flags": df.flags,
            "NamedAgg": pd.NamedAgg("value", "sum"),
            "NamedFunc": pd.NamedFunc("value", "sum"),
            "Grouper": pd.Grouper(key="key"),
            "ExcelFile": workbook,
            "io.formats.style.Styler": df.style,
            "io.parsers.TextFileReader": text,
            "api.typing.JsonReader": json,
            "api.typing.Expression": pd.col("value"),
            "api.typing.FrozenList": df.index.names,
            "api.typing.NAType": pd.NA,
            "api.typing.NaTType": pd.NaT,
            "api.typing.DataFrameGroupBy": df.groupby("key"),
            "api.typing.SeriesGroupBy": df.groupby("key")["value"],
            "api.typing.Rolling": s.rolling(2),
            "api.typing.RollingGroupBy": df.groupby("key").rolling(2),
            "api.typing.Expanding": s.expanding(),
            "api.typing.ExpandingGroupBy": df.groupby("key").expanding(),
            "api.typing.ExponentialMovingWindow": s.ewm(alpha=0.5),
            "api.typing.ExponentialMovingWindowGroupBy": df.groupby("key").ewm(
                alpha=0.5
            ),
            "api.typing.Window": s.rolling(2, win_type="boxcar"),
            "api.typing.Resampler": timed.resample("2D"),
            "api.typing.DatetimeIndexResamplerGroupBy": timed.groupby(
                [0, 0, 1]
            ).resample("2D"),
            "api.typing.TimedeltaIndexResamplerGroupBy": s.set_axis(dates - dates[0])
            .groupby([0, 0, 1])
            .resample("2D"),
            "api.indexers.BaseIndexer": pd.api.indexers.BaseIndexer(window_size=2),
            "api.indexers.FixedForwardWindowIndexer": pd.api.indexers.FixedForwardWindowIndexer(
                window_size=2
            ),
            "api.indexers.VariableOffsetWindowIndexer": pd.api.indexers.VariableOffsetWindowIndexer(
                index=dates, offset=pd.offsets.Day()
            ),
            "arrays.ArrowExtensionArray": lists.array,
            "arrays.ArrowStringArray": pd.array(["x"], dtype="string[pyarrow]"),
            "arrays.StringArray": pd.array(["x"], dtype="string[python]"),
            "arrays.IntegerArray": pd.array([1, None], dtype="Int64"),
            "arrays.FloatingArray": pd.array([1, None], dtype="Float64"),
            "arrays.BooleanArray": pd.array([True, None], dtype="boolean"),
            "arrays.IntervalArray": pd.interval_range(0, 2).array,
            "arrays.PeriodArray": dates.to_period("D").array,
            "arrays.TimedeltaArray": (dates - dates[0]).array,
            "arrays.DatetimeArray": dates.array,
            "arrays.SparseArray": sparse.array,
            "arrays.NumpyExtensionArray": pd.arrays.NumpyExtensionArray(np.arange(3)),
            "tseries.holiday.Holiday": pd.tseries.holiday.Holiday(
                "Day", month=3, day=1
            ),
            "tseries.holiday.AbstractHolidayCalendar": pd.tseries.holiday.AbstractHolidayCalendar(),
        }
        for bits in (8, 16, 32, 64):
            for stem in ["Int", "UInt"] + (["Float"] if bits >= 32 else []):
                name = f"{stem}{bits}Dtype"
                return_objects[name] = getattr(pd, name)()
        for key in pd.offsets.__all__:
            return_objects["tseries.offsets." + key] = getattr(pd.offsets, key)()
        yield {"pandas." + name: obj for name, obj in return_objects.items()}


if __name__ == "__main__":
    with instances() as objects:
        for name, obj in objects.items():
            print(name, type(obj).__name__)
