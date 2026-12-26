"""Cover contracts reached through an accessor, value or intermediate object."""

from __future__ import annotations

import warnings

from .model import DOCS
from .routes import T
from .surface import qualified


def interchange(c):
    import pandas as pd
    from pandas.core.interchange import dataframe_protocol as protocol

    prefix = "pandas.api.interchange.DataFrame"
    owner = prefix + ".get_column"
    column = owner + "()"
    with warnings.catch_warnings(record=True) as notices:
        warnings.simplefilter("always")
        df = pd.DataFrame({"v": [2, 3], "c": pd.Categorical(["a", "b"])})
        actual = df.__dataframe__()
        sample = actual.get_column(0)
        buffers = sample.get_buffers()
        categorical = actual.get_column_by_name("c").describe_categorical
    notes = " ".join(sorted({n.category.__name__ for n in notices}))
    rows = []
    fields = {
        "size": "Compare length with the row count after slicing and partitioning.",
        "offset": "Trace the start of sliced data in its parent buffer. Distinguish element offsets from byte offsets.",
        "null_count": "Count missing entries independently. Check nullable, empty and all-valid input.",
        "dtype": "Decode kind, bit width, format string and byte order. Check that the data buffer agrees.",
        "get_buffers": "Reconstruct a column from data, validity and offsets. Check null representation, offset units and lifetime.",
        "describe_null": "Compare the reported null convention with sentinel values or the validity mask.",
        "describe_categorical": "Reconstruct category labels from codes and the dictionary. Inspect ordering and missing codes.",
        "num_chunks": "Compare the declared chunk count with iteration and check empty partitions.",
        "get_chunks": "Concatenate chunks in order. Check size constraints, copy permissions and schema consistency.",
        "metadata": "Check label and index metadata through slicing and round trips.",
        "bufsize": "Check byte length against physical element width, alignment, offsets and packed masks.",
        "ptr": "Inspect buffer identity and ownership through supported consumers, including empty arrays.",
        "__dlpack__": "Check supported dtypes, copy restrictions, stream negotiation and producer lifetime.",
        "__dlpack_device__": "Compare the reported device type and identifier with a consumer of the exported array.",
    }

    def register(cls, obj, leaf, expr, section):
        name = qualified(cls) + "." + leaf
        target = qualified(type(obj)) + "." + leaf
        src = c.info["index"].defs.get(target) or c.info["index"].defs[name]
        rows.append((owner, expr, name, target, notes, src))
        c.target(
            expr,
            owner,
            "protocol member",
            "interchange",
            section,
            fields[leaf],
            scope="protocol",
            source=src,
            evidence="interchange protocol",
        )

    for leaf in sorted(protocol.Column.__abstractmethods__):
        register(protocol.Column, sample, leaf, column + "." + leaf, "Columns")
    for key in sorted(buffers):
        expr = f"{column}.get_buffers()[{key!r}]"
        c.target(
            expr,
            owner,
            "buffer",
            "interchange",
            "Column buffers",
            "Check when the buffer can be absent. Compare dtype, alignment, byte order and length against the column metadata.",
            scope="protocol",
            value=key,
            evidence="buffer mapping",
        )
        for leaf in sorted(protocol.Buffer.__abstractmethods__):
            register(
                protocol.Buffer,
                buffers["data"][0],
                leaf,
                expr + "[0]." + leaf,
                "Buffer methods",
            )
    for key in sorted(categorical):
        c.target(
            f"{column}.describe_categorical[{key!r}]",
            owner,
            "categorical field",
            "interchange",
            "Categorical metadata",
            fields["describe_categorical"],
            scope="protocol",
            value=key,
            evidence="categorical mapping",
        )
    c.csv(
        "interfaces/interchange.csv",
        "symbol contract protocol provider warning source",
        rows,
    )


def options(c):
    groups = {}
    for t in tuple(c.targets.values()):
        if t.kind == "option":
            parts = t.parameter.split(".")
            for n in range(1, len(parts)):
                groups[".".join(parts[:n])] = t.reference
    for prefix, reference in sorted(groups.items()):
        key = "pandas.options." + prefix
        c.target(
            key,
            "pandas.options",
            "option namespace",
            "options",
            prefix.split(".")[0],
            "Check direct attribute access, completion and invalid subkeys against the registered option paths.",
            parameter=prefix,
            reference=reference,
            evidence="option namespace",
        )
    owner = "pandas.plotting.plot_params"
    for name in ("xaxis.compat", "x_compat"):
        c.target(
            f"{owner}[{name!r}]",
            owner,
            "plot setting",
            "plotting",
            "Date coordinates",
            "Check equivalent spellings, nested contexts and restoration of date-axis plotting behavior.",
            parameter="key",
            value=repr(name),
            evidence="plot parameter",
        )
    from pandas.plotting import PlotAccessor

    for owner in ("DataFrame", "Series"):
        prop = T + owner + "GroupBy.plot"
        for kind in PlotAccessor._all_kinds:
            target = "pandas." + owner + ".plot." + kind
            if target not in c.entries:
                raise ValueError(target)
            c.target(
                prop + "." + kind,
                prop,
                "group plot",
                "plotting",
                prop,
                "Check method availability for the selected object. Compare plotted coordinates, axes and labels with plotting each group separately.",
                parameter="kind",
                value=repr(kind),
                target=target,
                evidence="plot accessor",
            )
    c.csv(
        "interfaces/plotting.csv",
        "symbol contract value target",
        (
            (t.owner, t.contract, t.value, t.target)
            for t in c.targets.values()
            if t.group == "plotting"
        ),
    )


def extension_hooks(c):
    array = "pandas.api.extensions.ExtensionArray"
    dtype = "pandas.api.extensions.ExtensionDtype"
    guide = DOCS + "development/extending.html"
    release = DOCS + "whatsnew/v3.1.0.html#other-enhancements"
    contracts = []
    for base, hook, provider, reference, question in (
        (
            dtype,
            "__from_arrow__",
            "pandas.Int64Dtype.__from_arrow__",
            guide,
            "Implement the optional hook on an extension dtype. Verify chunk order, empty chunks, validity and storage ownership during Arrow conversion.",
        ),
        (
            array,
            "__arrow_array__",
            "pandas.arrays.IntegerArray.__arrow_array__",
            guide,
            "Pass a nullable extension array to Arrow with and without a requested type. Check slices, null positions, unsafe casts and the lifetime of shared buffers.",
        ),
        (
            array,
            "__array_priority__",
            "pandas.arrays.IntegerArray.__array_priority__",
            guide,
            "Combine a NumPy array and an extension array in both operand orders. Check which implementation handles the operation and whether the result preserves nulls and the extension dtype.",
        ),
        (
            array,
            "_HANDLED_TYPES",
            "pandas.arrays.BooleanArray._HANDLED_TYPES",
            c[array].reference,
            "Compare the operand types declared by an extension array with its ufunc dispatch. Check mixed operands and deferral to a labeled container.",
        ),
    ):
        key = base + "." + hook
        if key not in c.entries:
            c.target(
                key,
                base,
                "extension hook",
                "extensions",
                base,
                question,
                scope="protocol",
                reference=reference,
                target=provider,
                source=c[provider].source,
                evidence="example implementation",
            )
        contracts.append((base, key, provider, reference, c[provider].source))
    for base, hook, reference in (
        (dtype, "_get_plot_converter", release),
        (array, "_cast_pointwise_result", release),
        (array, "_from_scalars", c[array].reference),
    ):
        key = base + "." + hook
        contracts.append((base, key, key, reference, c[key].source))
    c.csv(
        "interfaces/extensions.csv",
        "symbol contract provider reference source",
        contracts,
    )
    rows = []
    for e in c.entries.values():
        if e.scope == "protocol" and e.progress == e.symbol:
            rows.append((e.symbol, e.owner, e.leaf, e.base_class, e.source))
    c.csv("interfaces/hooks.csv", "symbol owner hook declaring_class source", rows)


def collect(c):
    interchange(c)
    options(c)
    extension_hooks(c)
