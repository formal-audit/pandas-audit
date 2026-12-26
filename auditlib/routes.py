"""Recognize pandas receivers and expressions as syntax. No user code is run."""

from __future__ import annotations

import ast

SHORT = {
    "pd": "pandas",
    "pandas": "pandas",
    "df": "pandas.DataFrame",
    "frame": "pandas.DataFrame",
    "s": "pandas.Series",
    "ser": "pandas.Series",
    "series": "pandas.Series",
    "idx": "pandas.Index",
    "index": "pandas.Index",
    "ts": "pandas.Timestamp",
    "mi": "pandas.MultiIndex",
    "gb": "pandas.api.typing.DataFrameGroupBy",
    "styler": "pandas.io.formats.style.Styler",
    "store": "pandas.HDFStore",
}
T = "pandas.api.typing."
DF = "pandas.DataFrame"
SER = "pandas.Series"
EXPR = T + "Expression"
QCUT = "pandas.qcut(x=Expression)"
READER = "pandas.io.parsers.TextFileReader"
SAS = T + "SASReader"
SAS_READERS = {
    "sas7bdat": "pandas.io.sas.sas7bdat.SAS7BDATReader",
    "xport": "pandas.io.sas.sas_xport.XportReader",
}
FLOAT_FORMAT = "pandas.options.display.float_format"
TABLE_ITERATOR = "pandas.io.pytables.TableIterator"
ITERABLE_READERS = {
    "pandas.read_csv": READER,
    "pandas.read_table": READER,
    "pandas.read_fwf": READER,
    "pandas.read_sas": SAS,
    "pandas.read_stata": "pandas.io.stata.StataReader",
    "pandas.read_hdf": TABLE_ITERATOR,
    "pandas.HDFStore.select": TABLE_ITERATOR,
    "pandas.HDFStore.select_as_multiple": TABLE_ITERATOR,
}
CHUNK_READERS = {
    **ITERABLE_READERS,
    "pandas.read_json": T + "JsonReader",
    "pandas.read_sql": DF,
    "pandas.read_sql_query": DF,
    "pandas.read_sql_table": DF,
}
HANDLE_OWNERS = {
    READER,
    "pandas.io.parsers.readers.TextFileReader",
    T + "JsonReader",
    "pandas.io.stata.StataWriter",
    SAS,
    *SAS_READERS.values(),
}
SCALAR = object()
EXCHANGE = "pandas.api.interchange.DataFrame"
COLUMN = EXCHANGE + ".get_column()"

# A producer is a lookup hint for a following method. Its return can depend on data.
PRODUCERS = {
    "pandas.col": EXPR,
    "pandas.date_range": "pandas.DatetimeIndex",
    "pandas.bdate_range": "pandas.DatetimeIndex",
    "pandas.timedelta_range": "pandas.TimedeltaIndex",
    "pandas.period_range": "pandas.PeriodIndex",
    "pandas.interval_range": "pandas.IntervalIndex",
    "pandas.merge": DF,
    "pandas.merge_asof": DF,
    "pandas.merge_ordered": DF,
    "pandas.pivot": DF,
    "pandas.pivot_table": DF,
    "pandas.crosstab": DF,
    "pandas.melt": DF,
    "pandas.wide_to_long": DF,
    "pandas.get_dummies": DF,
    "pandas.json_normalize": DF,
    DF + ".style": "pandas.io.formats.style.Styler",
    DF + ".flags": "pandas.Flags",
    SER + ".flags": "pandas.Flags",
    DF + ".index": "pandas.Index",
    DF + ".columns": "pandas.Index",
    SER + ".index": "pandas.Index",
    DF + ".groupby": T + "DataFrameGroupBy",
    SER + ".groupby": T + "SeriesGroupBy",
    DF + ".__dataframe__": EXCHANGE,
    EXCHANGE + ".select_columns": EXCHANGE,
    EXCHANGE + ".select_columns_by_name": EXCHANGE,
    EXCHANGE + ".__dataframe__": EXCHANGE,
    EXCHANGE + ".column_names": "pandas.Index",
    SER + ".to_frame": DF,
    SER + ".str.get_dummies": DF,
    SER + ".dt.components": DF,
    SER + ".dt.isocalendar": DF,
    SER + ".str.extractall": DF,
    SER + ".struct.explode": DF,
    READER + ".get_chunk": DF,
    READER + ".read": DF,
}
for owner in sorted(HANDLE_OWNERS):
    PRODUCERS[owner + ".handles"] = "pandas.io.common.IOHandles"
for suffix in (
    "csv",
    "table",
    "fwf",
    "json",
    "parquet",
    "feather",
    "excel",
    "stata",
    "sas",
    "spss",
    "xml",
    "sql",
    "sql_table",
    "sql_query",
    "orc",
    "iceberg",
):
    PRODUCERS["pandas.read_" + suffix] = DF
for owner in (DF, SER):
    for name, cls in (
        ("resample", "Resampler"),
        ("rolling", "Rolling"),
        ("expanding", "Expanding"),
        ("ewm", "ExponentialMovingWindow"),
    ):
        PRODUCERS[owner + "." + name] = T + cls
        if name != "resample":
            PRODUCERS[T + owner.split(".")[-1] + "GroupBy." + name] = (
                T + cls + "GroupBy"
            )
    for name in (
        "copy",
        "rename",
        "astype",
        "convert_dtypes",
        "replace",
        "sort_values",
        "sort_index",
        "dropna",
        "fillna",
        "reindex",
        "ffill",
        "bfill",
        "set_axis",
        "shift",
        "head",
        "tail",
        "round",
        "clip",
    ):
        PRODUCERS[owner + "." + name] = owner
for name in (
    "assign",
    "merge",
    "join",
    "set_index",
    "reset_index",
    "query",
    "drop",
    "filter",
    "pivot",
    "melt",
    "select_dtypes",
    "from_dict",
    "from_records",
    "pivot_table",
):
    PRODUCERS[DF + "." + name] = DF
for name in ("str", "dt", "cat", "list", "struct", "sparse"):
    PRODUCERS[SER + "." + name] = SER + "." + name
for name in (
    "Index",
    "RangeIndex",
    "MultiIndex",
    "CategoricalIndex",
    "IntervalIndex",
    "PeriodIndex",
    "DatetimeIndex",
    "TimedeltaIndex",
):
    for method in (
        "from_arrays",
        "from_tuples",
        "from_product",
        "from_frame",
        "from_breaks",
        "from_fields",
        "from_ordinals",
    ):
        PRODUCERS["pandas." + name + "." + method] = "pandas." + name

BINARY = {
    ast.Add: "add",
    ast.Sub: "sub",
    ast.Mult: "mul",
    ast.Div: "truediv",
    ast.FloorDiv: "floordiv",
    ast.Pow: "pow",
    ast.Mod: "mod",
    ast.BitAnd: "and",
    ast.BitOr: "or",
    ast.BitXor: "xor",
    ast.MatMult: "matmul",
    ast.Lt: "lt",
    ast.Gt: "gt",
    ast.Eq: "eq",
    ast.NotEq: "ne",
    ast.LtE: "le",
    ast.GtE: "ge",
}
UNARY = {ast.Invert: "invert", ast.UAdd: "pos", ast.USub: "neg"}
BUILTINS = {
    name: "__" + name + "__"
    for name in (
        "len",
        "iter",
        "reversed",
        "abs",
        "round",
        "bool",
        "str",
        "repr",
        "hash",
        "int",
        "float",
        "next",
        "bytes",
    )
}


def constant(node):
    if isinstance(node, ast.Constant):
        return node.value
    if (
        isinstance(node, ast.UnaryOp)
        and isinstance(node.op, ast.USub)
        and isinstance(node.operand, ast.Constant)
    ) and type(node.operand.value) in (int, float):
        return -node.operand.value
    return SCALAR


def is_expression(name):
    return name == EXPR or name.startswith(EXPR + ".")


def deferred_input(node):
    arg = (
        node.args[0]
        if node.args
        else next((k.value for k in node.keywords if k.arg == "x"), None)
    )
    return is_expression(receiver(arg))


def stream_form(keywords):
    if keywords.get("iterator") is True:
        return "iterator=True"
    if keywords.get("chunksize") is not None:
        return "chunksize=..."
    return ""


def sas_format(node, keywords):
    fmt = keywords.get("format")
    if fmt is not None:
        return fmt.lower() if isinstance(fmt, str) else ""
    filename = (
        constant(node.args[0]) if node.args else keywords.get("filepath_or_buffer")
    )
    if isinstance(filename, str):
        for suffix, name in ((".xpt", "xport"), (".sas7bdat", "sas7bdat")):
            if suffix in filename.lower():
                return name
    return ""


def producer(base, node=None):
    if not isinstance(node, ast.Call):
        return PRODUCERS.get(base, base)
    if base == "pandas.qcut" and deferred_input(node):
        return EXPR
    if base == "pandas.get_option" and node.args:
        option = constant(node.args[0])
        if isinstance(option, str):
            return "pandas.options." + option
    if base.startswith(EXPR + "."):
        method = SER + base[len(EXPR) :]
        result = producer(method, node)
        if result.startswith(T) or result == DF:
            return result
        return EXPR
    if base in {EXCHANGE + ".get_column", EXCHANGE + ".get_column_by_name"}:
        return COLUMN
    if base.startswith(COLUMN) and base.endswith(
        (".get_buffers", ".__dlpack_device__")
    ):
        return base + "()"
    if base == "pandas.next" and node.args:
        values = receiver(node.args[0])
        if values == EXCHANGE + ".get_chunks":
            return EXCHANGE
        if values in {COLUMN + ".get_chunks", EXCHANGE + ".get_columns"}:
            return COLUMN
    kw = {k.arg: constant(k.value) for k in node.keywords}
    chunk = stream_form(kw)
    if base.endswith(
        (".ExponentialMovingWindow.online", ".ExponentialMovingWindowGroupBy.online")
    ) or base in {"pandas.HDFStore.get_storer", "pandas.Index.groupby"}:
        return base + "()"
    if chunk and base in CHUNK_READERS:
        result = CHUNK_READERS[base]
        if result == TABLE_ITERATOR:
            return base + "(iterator=True)"
        if result == SAS:
            return SAS_READERS.get(sas_format(node, kw), SAS)
        return result
    if base.endswith(".rolling") and kw.get("win_type") is not None:
        return T + "Window"
    for container in (SER, "pandas.Index", "pandas.CategoricalIndex"):
        if base.startswith(container + ".str.") and base.rsplit(".", 1)[-1] in {
            "split",
            "rsplit",
            "partition",
            "rpartition",
            "extract",
        }:
            if kw.get("expand", not base.endswith("split")) is True:
                return (
                    DF
                    if container == SER or base.endswith(".extract")
                    else "pandas.MultiIndex"
                )
            return SER if container == SER else "pandas.Index"
    if base.startswith((SER + ".str.", SER + ".dt.")):
        return PRODUCERS.get(base, SER)
    if base.startswith("pandas.io.formats.style.Styler.") and not base.split(".")[
        -1
    ].startswith("to_"):
        return "pandas.io.formats.style.Styler"
    if base.startswith((T + "DataFrameGroupBy.", T + "SeriesGroupBy.")):
        return PRODUCERS.get(base, DF if "DataFrameGroupBy" in base else SER)
    return PRODUCERS.get(base, base)


def root(name, aliases=None):
    if aliases is not None:
        return aliases.get(name, "")
    if name in SHORT:
        return SHORT[name]
    if name in {
        "DataFrameGroupBy",
        "SeriesGroupBy",
        "Rolling",
        "Expanding",
        "Resampler",
        "Window",
        "ExponentialMovingWindow",
        "JsonReader",
        "Expression",
        "RollingGroupBy",
        "ExpandingGroupBy",
        "ExponentialMovingWindowGroupBy",
    }:
        return T + name
    if name == "Styler":
        return "pandas.io.formats.style.Styler"
    if name == "TextFileReader":
        return READER
    return "pandas." + name


def subscript_receiver(base, slice_node):
    if is_expression(base):
        return EXPR
    if base in {
        SAS_READERS["sas7bdat"] + ".columns",
        SAS_READERS["xport"] + ".fields",
        SAS + ".fields",
        SAS + ".columns",
    }:
        return base + "[key]"
    if (
        base == COLUMN + ".describe_categorical"
        and constant(slice_node) == "categories"
    ):
        return COLUMN
    if (
        base in {EXCHANGE + ".metadata", COLUMN + ".metadata"}
        and constant(slice_node) == "pandas.index"
    ):
        return "pandas.Index"
    if base.startswith(COLUMN) and constant(slice_node) is not SCALAR:
        return f"{base}[{constant(slice_node)!r}]"
    if base == EXCHANGE + ".get_columns":
        return COLUMN
    if base in {DF, T + "DataFrameGroupBy"}:
        if isinstance(slice_node, (ast.List, ast.Slice)):
            return base
        return SER if base == DF else T + "SeriesGroupBy"
    if base in {DF + ".loc", DF + ".iloc"}:
        dimensions = (
            slice_node.elts if isinstance(slice_node, ast.Tuple) else [slice_node]
        )
        return SER if any(isinstance(axis, ast.Constant) for axis in dimensions) else DF
    if base in {SER + ".loc", SER + ".iloc"}:
        return SER
    return base


def receiver(node, aliases=None):
    if isinstance(node, ast.Name):
        return root(node.id, aliases)
    if isinstance(node, ast.Attribute):
        parent = receiver(node.value, aliases)
        if not parent:
            return ""
        full = parent + "." + node.attr
        if parent in HANDLE_OWNERS and node.attr == "handles":
            return PRODUCERS[full]
        if full in {
            EXPR + ".index",
            EXPR + ".flags",
            EXPR + ".columns",
            EXPR + ".style",
            EXPR + ".dt.components",
        }:
            suffix = full[len(EXPR) :]
            return PRODUCERS.get(SER + suffix) or PRODUCERS[DF + suffix]
        if full in {
            DF + ".style",
            DF + ".index",
            DF + ".columns",
            SER + ".index",
            DF + ".flags",
            SER + ".flags",
        }:
            return PRODUCERS[full]
        return full
    if isinstance(node, ast.Call):
        base = receiver(node.func, aliases)
        return producer(base, node) if base else ""
    if isinstance(node, ast.Subscript):
        return subscript_receiver(receiver(node.value, aliases), node.slice)
    if isinstance(node, ast.BinOp) and type(node.op) in BINARY:
        operands = (node.left, node.right)
    elif (
        isinstance(node, ast.Compare)
        and len(node.ops) == 1
        and type(node.ops[0]) in BINARY
    ):
        operands = (node.left, node.comparators[0])
    elif isinstance(node, ast.UnaryOp) and type(node.op) in UNARY:
        operands = (node.operand,)
    else:
        return ""
    if any(is_expression(receiver(op, aliases)) for op in operands):
        return EXPR
    return ""


def qualified_expr(node, aliases=None):
    if isinstance(node, ast.Attribute):
        prefix = receiver(node.value, aliases)
        return prefix + "." + node.attr if prefix else ""
    if isinstance(node, ast.Name):
        return root(node.id, aliases)
    return ""


def candidates(node):
    """Yield the most specific indexed call form first, then its public entry."""
    if isinstance(node, ast.Call):
        if isinstance(node.func, ast.Name) and node.func.id in BUILTINS and node.args:
            if node.func.id == "next" and isinstance(node.args[0], ast.Call):
                yield "next(" + qualified_expr(node.args[0].func) + "())"
            yield receiver(node.args[0]) + "." + BUILTINS[node.func.id]
            return
        base = qualified_expr(node.func)
        if isinstance(node.func, ast.Call):
            returned = receiver(node.func)
            if returned == FLOAT_FORMAT or is_expression(returned):
                yield returned + ".__call__"
        if base == FLOAT_FORMAT:
            yield FLOAT_FORMAT + ".__call__"
        if not base:
            return
        if base == "pandas.qcut" and deferred_input(node):
            yield QCUT
        if base in CHUNK_READERS:
            options = {k.arg: constant(k.value) for k in node.keywords}
            form = stream_form(options)
            if base == "pandas.read_sas" and form:
                fmt = sas_format(node, options)
                if fmt in SAS_READERS:
                    yield f"{base}(format={fmt!r}, {form})"
            if form:
                yield f"{base}({form})"
        if node.args and base in {
            "pandas.get_option",
            "pandas.set_option",
            "pandas.reset_option",
            "pandas.describe_option",
            "pandas.option_context",
        }:
            field = constant(node.args[0])
            if isinstance(field, str):
                yield "pandas.options." + field
        if node.args and (
            base
            in {
                "pandas.tseries.frequencies.to_offset",
                "pandas.api.types.pandas_dtype",
                "pandas.eval",
                DF + ".query",
                DF + ".eval",
            }
            or base.endswith(("GroupBy.agg", "GroupBy.transform", "GroupBy.aggregate"))
        ):
            literal = constant(node.args[0])
            if isinstance(literal, str):
                name = (
                    base.removesuffix(".aggregate") + ".agg"
                    if base.endswith(".aggregate")
                    else base
                )
                if base.endswith(".to_offset") and any(
                    k.arg == "is_period" and constant(k.value) is True
                    for k in node.keywords
                ):
                    yield f"{base}({literal!r}, is_period=True)"
                yield f"{name}({literal!r})"
        for kw in node.keywords:
            value = constant(kw.value)
            if kw.arg and value is not SCALAR:
                yield f"{base}({kw.arg}={value!r})"
        for kw in node.keywords:
            if kw.arg:
                yield f"{base}({kw.arg}=...)"
        if base.endswith((".plot", ".nth", ".loc", ".iloc")):
            yield base + ".__call__"
        yield base
    elif isinstance(node, ast.Attribute):
        yield qualified_expr(node)
        if node.attr in {"__getitem__", "__setitem__"}:
            yield receiver(node.value) + (
                "[key]" if node.attr == "__getitem__" else "[key] = value"
            )
        if isinstance(node.value, ast.Call):
            for candidate in candidates(node.value):
                yield candidate + "." + node.attr
                yield candidate + "()." + node.attr
    elif isinstance(node, ast.Name):
        yield root(node.id)
    elif isinstance(node, ast.Subscript):
        if (
            receiver(node.value).startswith(
                (COLUMN, EXCHANGE + ".metadata", SAS_READERS["xport"] + ".", SAS + ".")
            )
            or qualified_expr(node.value) == "pandas.plotting.plot_params"
        ):
            field = constant(node.slice)
            if field is not SCALAR:
                yield f"{receiver(node.value)}[{field!r}]"
        if isinstance(node.value, ast.Call):
            field = constant(node.slice)
            if field is not SCALAR:
                for parent in candidates(node.value):
                    yield f"{parent}[{field!r}]"
                    yield f"{parent}()[{field!r}]"
        base = qualified_expr(node.value) or receiver(node.value)
        if is_expression(base):
            yield EXPR + ".__getitem__"
        yield base + "[key]"
        yield base + ".__getitem__"
        yield base
    elif (
        isinstance(node, ast.BinOp)
        or isinstance(node, ast.Compare)
        and len(node.ops) == 1
    ):
        op = node.op if isinstance(node, ast.BinOp) else node.ops[0]
        right = node.right if isinstance(node, ast.BinOp) else node.comparators[0]
        if type(op) in BINARY:
            method = BINARY[type(op)]
            yield receiver(node.left) + ".__" + method + "__"
            if isinstance(node, ast.BinOp):
                yield receiver(right) + ".__r" + method + "__"
            else:
                reverse = {
                    "lt": "gt",
                    "gt": "lt",
                    "le": "ge",
                    "ge": "le",
                    "ne": "ne",
                    "eq": "eq",
                }
                yield receiver(right) + ".__" + reverse[method] + "__"
        if isinstance(op, (ast.In, ast.NotIn)):
            yield receiver(right) + ".__contains__"
    elif isinstance(node, ast.UnaryOp) and type(node.op) in UNARY:
        yield receiver(node.operand) + ".__" + UNARY[type(node.op)] + "__"
    elif isinstance(node, (ast.Assign, ast.Delete)) and len(node.targets) == 1:
        target = node.targets[0]
        if isinstance(target, ast.Subscript):
            name = qualified_expr(target.value) or receiver(target.value)
            delete = isinstance(node, ast.Delete)
            yield (
                ("del " if delete else "")
                + name
                + "[key]"
                + ("" if delete else " = value")
            )
            yield name + (".__delitem__" if delete else ".__setitem__")


def paths(query):
    query = query.strip()
    if len(query) > 4096:
        raise ValueError("Expression is too long")
    yield query
    if query.startswith("pd."):
        yield "pandas." + query[3:]
    elif not query.startswith("pandas."):
        yield "pandas." + query
    try:
        parsed = ast.parse(query)
        if len(parsed.body) != 1:
            return
        expr = parsed.body[0]
        yield from candidates(expr.value if isinstance(expr, ast.Expr) else expr)
    except (SyntaxError, RecursionError, ValueError):
        return
