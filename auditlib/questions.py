"""Choose review questions by receiver, operation and public contract."""

from __future__ import annotations

import re
from functools import cache
from pathlib import Path

from . import extension_tests


@cache
def prompts():
    rules = {}
    for filename in ("questions.txt", "operations.txt"):
        for line in (
            Path(__file__).with_name(filename).read_text(encoding="utf-8").splitlines()
        ):
            names, text = line.split(" | ")
            for key in names.split():
                if key in rules:
                    raise ValueError("Ambiguous prompt " + key)
                rules[key] = text
    return rules


def operator(leaf):
    op = leaf.strip("_")
    if op in {"setitem", "delitem", "getitem"}:
        return "Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data."
    if op in {"enter", "exit", "next"}:
        return "Check early exit, normal exhaustion, exception propagation and ownership of resources."
    if op in {
        "getstate",
        "setstate",
        "reduce",
        "reduce_ex",
        "getnewargs",
        "getnewargs_ex",
    }:
        return "Round trip a trusted fixture. Compare class, metadata, dtype and missing values across supported protocols."
    if op in {
        "repr",
        "str",
        "format",
        "repr_latex",
        "repr_html",
        "repr_data_resource",
        "repr_mimebundle",
    }:
        return "Check truncation, escaping, Unicode labels, missing values and the influence of display settings."
    if op in {
        "len",
        "contains",
        "bool",
        "hash",
        "int",
        "float",
        "complex",
        "bytes",
        "index",
        "fspath",
    }:
        return "Check the Python protocol on empty, missing and boundary inputs. Verify return type and exception behavior."
    if op in {
        "constructor",
        "constructor_sliced",
        "constructor_expanddim",
        "finalize",
        "metadata",
    }:
        return "Exercise a subclass across slicing and reshaping. Inspect the constructed type, metadata propagation and sharing."
    if op in {
        "array_ufunc",
        "array_function",
        "array_wrap",
        "array_priority",
        "pandas_priority",
    }:
        return "Vary operand order and array priority. Check delegation, unsupported operands, label alignment and output dtype."
    if op in {"getattr", "missing", "call"}:
        return "Check forwarding, name collisions and exceptions when an argument or attribute is absent."
    if re.fullmatch("(r|i)?(and|or|xor|lshift|rshift)", op):
        return "Check nullable truth tables and bitwise results, including missing values and mixed operand types."
    if re.fullmatch(
        "(r|i)?(add|sub|mul|matmul|divmod|div|truediv|floordiv|mod|pow)|neg|pos|abs|round|trunc|floor|ceil|eq|ne|ge|le|gt|lt",
        op,
    ):
        return "Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation."
    return "Exercise the hook through its caller. Check argument order, return type, ownership and fallback behavior."


def question(e):
    name = e.symbol
    leaf = e.leaf
    parent = e.owner.split(".")[-1]
    if "extension-test" in e.origins:
        return extension_tests.question(e)
    if e.availability == "unresolved":
        return "Follow the manual redirect. Check the replacement path and whether the original spelling resolves on this build."
    if e.availability == "disabled":
        return "Check that hashing an instance raises TypeError. Compare membership in a set with the hashability of individual labels and values."
    if e.availability == "conditional":
        return "Trace the assignment condition through the provider. Compare availability before and after that operation, the stored value and invalidation on reuse."
    if e.scope == "compatibility":
        return "Check the warning category, suggested spelling and access path in an isolated process."
    if e.kind == "module":
        if e.availability == "attribute" or e.alias:
            return "Check attribute access and direct import independently. Record the providing module and its exports."
        return "Check fresh import, exported names, lazy attributes and optional dependency behavior."
    if e.kind == "exception":
        if leaf.endswith("Warning") or leaf == "ChainedAssignmentError":
            return "Trigger the warning at a public call site. Check its category, message, stack level and behavior under warnings-as-errors."
        return "Trigger the documented failure with minimal input. Check type, message, exception chaining and state after failure."
    if e.kind == "type alias":
        return "Compare the declared alternatives with accepting call sites. Test a boundary case and an unsupported value."
    if (
        e.module == "pandas.api.types"
        and leaf.startswith("is_")
        and leaf != "is_dtype_equal"
    ):
        return "Check the predicate on scalars, arrays, dtype objects and nullable variants. Include empty input and a near miss."
    if e.owner.startswith("pandas.api.typing.aliases."):
        if parent == "SequenceNotStr":
            return "Use a custom sequence with repeated values and compare indexing, membership and iteration. Check the treatment of a bare string."
        return "Exercise a file-like object through a reader or writer. Check position, short transfers, text versus binary data, seek support and who closes it."
    if e.owner == "pandas.api.extensions.no_default":
        return "Compare the sentinel name and stored value with its identity after a round trip. Distinguish an omitted parameter from an explicit value."
    if e.owner.startswith("pandas.tseries.holiday.") and parent in {
        "MO",
        "TU",
        "WE",
        "TH",
        "FR",
        "SA",
        "SU",
    }:
        return "Compare the weekday and occurrence with the dates produced by a relative holiday rule. Include a negative occurrence and a month boundary."
    if e.owner == "pandas.plotting.plot_params":
        return "Check key aliases and plotting state before and after a nested context, including exception handling and restoration."
    if name == "pandas.api.internals.create_dataframe_from_blocks":
        return "Construct a frame from valid placements and transposed numeric blocks. Check column order, dtype and sharing against a standard constructor."
    if name == "pandas.io.common.IOHandles" or parent == "IOHandles":
        return "Compare caller-owned streams with handles opened by pandas. Inspect compression, wrapper detachment, repeated closure and cleanup on exceptions."
    if name == "pandas.io.pytables.TableIterator" or parent == "TableIterator":
        return "Read past a short final chunk and compare with eager selection. Check early closure and the lifetime of an externally opened store."
    if name == "pandas.io.sql.SQLTable":
        return "Inspect table name, schema, key order and value conversion in the callable passed to a SQL writer."
    if name == "pandas.array":
        return "Compare inferred and requested storage for mixed scalars and missing values. Verify length, dtype, mask and copying."
    if e.kind == "class" and re.fullmatch(r"(U?Int|Float)\d+Dtype|BooleanDtype", leaf):
        return "Check dtype identity, scalar type, missing value and the associated array. Test casts at representable limits."
    if (
        e.owner.endswith("Offset")
        or e.owner.startswith(
            (
                "pandas.offsets.",
                "pandas.tseries.offsets.",
                "pandas.tseries.api.offsets.",
            )
        )
    ) and leaf in {
        "start",
        "end",
        "week",
        "weekday",
        "hour",
        "minute",
        "second",
        "month",
        "year",
        "quarter",
        "day",
        "normalize",
        "name",
        "rule_code",
        "freqstr",
    }:
        return "Rebuild the calendar rule from its settings and compare forward and backward application across a boundary."
    if name.startswith("pandas.api.typing.") and parent.endswith(
        ("GroupBy", "Resampler")
    ):
        if leaf in {
            "size",
            "keys",
            "__iter__",
            "ngroups",
            "obj",
            "exclusions",
            "ndim",
            "level",
        }:
            return "Enumerate partitions, keys and labels. Compare missing-key membership, empty groups, row counts and input order."
        if leaf == "filter":
            return "Compute each predicate on a group and check retained rows, missing-key policy, order and callback input."
    if parent == "Period" and leaf == "asfreq":
        return "Check conversion at the start and end of the period across anchored frequencies."
    if parent in {"Timestamp", "Timedelta", "Period"}:
        if leaf == "replace":
            return "Replace one component at a time. Check invalid dates, daylight saving transitions, resolution and preserved fields."
        if leaf == "round":
            return "Check ties on both sides of the epoch, resolution and local time near a daylight saving transition."
    if (
        parent == "Timestamp"
        and leaf in {"min", "max"}
        or parent == "Timedelta"
        and leaf in {"min", "max"}
    ):
        return "Check the extremal value at each resolution and conversion one tick inside and outside the representable interval."
    if parent.endswith("Dtype") and leaf in {
        "type",
        "kind",
        "index_class",
        "itemsize",
        "numpy_dtype",
        "pyarrow_dtype",
        "storage",
        "isbuiltin",
        "isnative",
        "subdtype",
        "num",
        "subtype",
    }:
        return "Compare scalar type, storage, byte width and index selection with an array built from this dtype. Inspect nullable values and conversions."
    if parent in {"DataFrameGroupBy", "SeriesGroupBy", "Grouper"} and leaf in {
        "sort",
        "observed",
        "as_index",
        "group_keys",
        "level",
        "key",
        "binner",
    }:
        return "Compare the effective grouping settings with iteration and output labels. Check unsorted keys, missing entries, unused categories and index levels."
    if ("Resampler" in parent or parent == "TimeGrouper") and leaf in {
        "as_index",
        "group_keys",
        "sort",
        "ax",
        "binner",
        "convention",
        "key",
        "label",
        "origin",
        "fill_method",
        "limit",
        "how",
        "level",
    }:
        return "Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration."
    if parent.startswith(
        ("Rolling", "Expanding", "ExponentialMoving", "Window")
    ) and leaf in {
        "center",
        "exclusions",
        "method",
        "min_periods",
        "obj",
        "on",
        "step",
        "window",
        "win_type",
        "adjust",
        "alpha",
        "com",
        "halflife",
        "ignore_na",
        "span",
        "times",
    }:
        return "Compare the effective window parameters with the supplied arguments. Derive bounds or decay weights and check positions with missing values."
    if parent == "Version":
        return "Parse equivalent versions with distinct formatting. Check normalized components, release order, equality and hashing."
    if e.module == "pandas.errors" and leaf in {"args", "version"}:
        return "Trigger the diagnostic and compare the arguments and version information with the public call and warning category."
    if parent == "Styler" and e.kind in {"attribute", "property", "data"}:
        return "Trace this setting to a rendered table. Compare empty and populated subsets, repeated formatting and independence between style objects."
    if (
        parent
        in {
            "ExcelWriter",
            "ExcelFile",
            "TextFileReader",
            "JsonReader",
            "StataReader",
            "StataWriter",
            "SASReader",
            "SAS7BDATReader",
            "XportReader",
            "SQLTable",
        }
        and e.kind in {"attribute", "data", "property"}
        and leaf not in prompts()
    ):
        return "Compare the active format, options and metadata with the source. Inspect state before use, during a partial transfer and after closing."
    if parent in {
        "Holiday",
        "AbstractHolidayCalendar",
        "USFederalHolidayCalendar",
    } and e.kind in {"property", "attribute", "data"}:
        return "Apply the calendar rule to dates at both limits. Inspect weekday filters, observed dates and exclusions."
    if parent.endswith("Index") and leaf == "join":
        return "Enumerate matching positions on both sides for each join type. Verify returned labels and optional indexers."
    if name.startswith("pandas.api.interchange."):
        return "Reassemble columns and chunks using the advertised metadata. Check slicing, validity buffers, zero-copy constraints and lifetime."
    context = parent or e.module.split(".")[-1]
    prompt = prompts().get(context + "." + leaf, prompts().get(leaf))
    if not prompt and leaf.startswith("_"):
        prompt = operator(leaf)
    if prompt:
        if "GroupBy" in parent and leaf in GROUPED:
            return (
                "Compute each group separately, including an empty category. " + prompt
            )
        if "Resampler" in parent and leaf in GROUPED:
            return (
                "Assign observations to time bins by hand, including exact boundaries. "
                + prompt
            )
        if (
            parent.startswith(("Rolling", "Expanding", "ExponentialMoving", "Window"))
            and leaf in GROUPED
        ):
            extra = (
                "Reconstruct the decay weights and missing-value policy. "
                if "Exponential" in parent
                else "Enumerate eligible window members and minimum counts. "
            )
            return extra + prompt
        return prompt
    if e.alias:
        return "Compare with the linked spelling, including signature, warnings, return type and exception behavior."
    if e.kind == "class":
        return "Check constructor defaults, invariants, representation and behavior on empty or incompatible input."
    if e.kind in {"property", "attribute", "data"}:
        return "Compare the value and type with the underlying state. Check availability, mutability and invalidation after a change."
    return "Check the signature and preconditions, then compare values, metadata and failure behavior on empty and boundary inputs."


GROUPED = {
    "agg",
    "aggregate",
    "apply",
    "transform",
    "corr",
    "count",
    "cov",
    "max",
    "mean",
    "median",
    "min",
    "nunique",
    "quantile",
    "rank",
    "std",
    "var",
    "sum",
    "prod",
    "sem",
    "skew",
    "kurt",
    "first",
    "last",
    "all",
    "any",
    "idxmin",
    "idxmax",
    "cumsum",
    "cummin",
    "cummax",
    "cumprod",
    "diff",
    "pct_change",
    "shift",
    "ffill",
    "bfill",
    "interpolate",
    "describe",
    "ohlc",
    "value_counts",
}
