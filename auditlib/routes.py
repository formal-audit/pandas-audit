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
READER = "pandas.io.parsers.TextFileReader"
SCALAR = object()
EXCHANGE = "pandas.api.interchange.DataFrame"
COLUMN = EXCHANGE + ".get_column()"

# A producer is a lookup hint for a following method. Its return can depend on data.
PRODUCERS = {
    "pandas.col": T + "Expression",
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
    DF + ".__dataframe__": "pandas.api.interchange.DataFrame",
    SER + ".to_frame": DF,
    SER + ".str.get_dummies": DF,
    SER + ".dt.components": DF,
    SER + ".dt.isocalendar": DF,
    SER + ".str.extractall": DF,
    SER + ".struct.explode": DF,
    READER + ".get_chunk": DF,
    READER + ".read": DF,
}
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


def producer(base, node=None):
    if not isinstance(node, ast.Call):
        return PRODUCERS.get(base, base)
    if base in {EXCHANGE + ".get_column", EXCHANGE + ".get_column_by_name"}:
        return COLUMN
    if base == COLUMN + ".get_buffers":
        return base + "()"
    kw = {k.arg: constant(k.value) for k in node.keywords}
    chunk = kw.get("iterator") is True or (
        "chunksize" in kw and kw["chunksize"] is not None
    )
    if base.endswith(
        (".ExponentialMovingWindow.online", ".ExponentialMovingWindowGroupBy.online")
    ) or base in {"pandas.HDFStore.get_storer", "pandas.Index.groupby"}:
        return base + "()"
    if chunk:
        if base in {
            "pandas.read_hdf",
            "pandas.HDFStore.select",
            "pandas.HDFStore.select_as_multiple",
        }:
            return base + "(iterator=True)"
        if base in {"pandas.read_csv", "pandas.read_table", "pandas.read_fwf"}:
            return READER
        if base == "pandas.read_json":
            return T + "JsonReader"
        if base == "pandas.read_stata":
            return "pandas.io.stata.StataReader"
        if base == "pandas.read_sas":
            return T + "SASReader"
    if base.endswith(".rolling") and kw.get("win_type") is not None:
        return T + "Window"
    if base in {
        SER + ".str.split",
        SER + ".str.rsplit",
        SER + ".str.partition",
        SER + ".str.rpartition",
        SER + ".str.extract",
    }:
        return DF if kw.get("expand", not base.endswith("split")) is True else SER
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
        if not base:
            return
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
            receiver(node.value).startswith(COLUMN)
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
