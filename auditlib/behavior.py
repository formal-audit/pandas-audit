"""Map literal selectors, procedural protocols, result fields and dependent forms."""

from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path

from .questions import question
from .routes import CHUNK_READERS, DF, ITERABLE_READERS, SAS_READERS, SER, T


def modes(c):
    rules = {}
    for line in (
        Path(__file__)
        .with_name("parameters.txt")
        .read_text(encoding="utf-8")
        .splitlines()
    ):
        names, text = line.split(" | ")
        for key in names.split():
            if key in rules:
                raise ValueError(key)
            rules[key] = text
    choices = c.info["choices"]
    counts = Counter((n, p) for n, p, v in choices)
    rows = []
    for (name, p, v), origins in sorted(choices.items()):
        evidence = ", ".join(sorted(origins))
        contract = f"{name}({p}={v})"
        if counts[name, p] == 1 and v == "None":
            # A nullable annotation alone supplies no finite set of choices.
            rows.append((name, p, v, evidence, ""))
            continue
        text = rules.get(
            p,
            "Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations.",
        )
        if p == "method":
            text = c[name].question
        if p == "kind" and name.endswith(".plot"):
            text = "Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs."
        if p == "normalize" and c[name].leaf in {"value_counts", "crosstab"}:
            text = "Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums."
        target = ""
        if p == "kind" and name.endswith(".plot"):
            candidate = name + "." + v.strip("'")
            if candidate in c.entries:
                target = candidate
        rows.append((name, p, v, evidence, contract))
        c.target(
            contract,
            name,
            "choice",
            "modes",
            name,
            text,
            parameter=p,
            value=v,
            evidence=evidence,
            target=target,
        )
    c.csv("interfaces/choices.csv", "symbol parameter value evidence contract", rows)
    for (name, p), origins in sorted(c.info["callbacks"].items()):
        text = "Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception."
        if p in {"key", "usecols", "skiprows", "cond", "filter_func", "by", "mapper"}:
            text = "Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment."
        if p in {"func", "aggfunc", "arg", "other"}:
            text = "Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation."
        c.target(
            f"{name}({p}=...)",
            name,
            "callback",
            "callbacks",
            name,
            text,
            parameter=p,
            evidence=", ".join(sorted(origins)),
        )


def indexing(c):
    for name in (DF, SER):
        for selector, key in (
            ("at", "scalar label"),
            ("iat", "scalar position"),
            ("loc", "label"),
            ("iloc", "position"),
        ):
            owner = name + "." + selector
            for assignment in (False, True):
                text = c[owner].question
                if assignment:
                    text += " Check alignment of the assigned values, dtype compatibility, parent mutation and isolation of earlier views."
                c.target(
                    owner + "[key]" + (" = value" if assignment else ""),
                    owner,
                    "assignment" if assignment else "lookup",
                    "indexing",
                    name,
                    text,
                    parameter="key",
                    value=key,
                    evidence="indexer",
                )
    for name in (
        DF,
        SER,
        "pandas.Index",
        "pandas.MultiIndex",
        "pandas.Categorical",
        "pandas.api.extensions.ExtensionArray",
        T + "DataFrameGroupBy",
        T + "SeriesGroupBy",
        T + "Rolling",
        T + "Expanding",
        T + "Resampler",
        SER + ".list",
        "pandas.IndexSlice",
    ):
        for op, expr in (
            ("get", name + "[key]"),
            ("set", name + "[key] = value"),
            ("del", "del " + name + "[key]"),
        ):
            owner = name + ".__" + op + "item__"
            if name == "pandas.IndexSlice" and op == "get":
                owner = name
            if owner not in c.entries:
                continue
            text = c[owner].question
            if name in (SER, DF) and op == "get":
                text = "Compare scalar keys, lists, slices, callables and reordered boolean masks. Verify the result type, shared data and alignment."
            c.target(
                expr,
                owner,
                op + "item",
                "indexing",
                name,
                text,
                parameter="key",
                evidence="subscription",
            )
    for owner in (T + "DataFrameGroupBy.nth", T + "SeriesGroupBy.nth"):
        c.target(
            owner + "[key]",
            owner,
            "lookup",
            "indexing",
            owner.rpartition(".")[0],
            "Compare slices, position lists and negative positions with row selection within each group. Check duplicate positions.",
            parameter="key",
            evidence="group indexer",
        )


def fields(c):
    # A named return can describe the whole result. Split only tuple contracts.
    tuples = defaultdict(list)
    for name, cat, field, decl, _ in c.info["returns"]:
        if field or name.endswith("ExtensionArray._explode"):
            tuples[name, cat].append((field, decl))
    rows = []
    for (name, category), parts in sorted(tuples.items()):
        if len(parts) < 2:
            continue
        form = {
            "pandas.cut": "retbins=True",
            "pandas.qcut": "retbins=True",
            "pandas.Index.sort_values": "return_indexer=True",
        }.get(name, "")
        call = f"{name}({form})"
        if category == "Yields":
            call = f"next({call})"
        for i, (field, decl) in enumerate(parts):
            key = f"{call}[{i}]"
            label = field or ("values" if i == 0 else "counts")
            text = (
                f"Check `{label}` against the input and the companion fields. "
                + c[name].question
            )
            c.target(
                key,
                name,
                "field",
                "results",
                name,
                text,
                parameter=form.split("=")[0],
                value=label,
                evidence="manual " + category.lower(),
            )
            rows.append((name, key, category, i, label, decl, form))
    for name, param, labels in [
        (DF + ".align", "", ("left", "right")),
        (SER + ".align", "", ("left", "right")),
        (
            "pandas.Index.join",
            "return_indexers=True",
            ("index", "left positions", "right positions"),
        ),
        ("pandas.MultiIndex.get_loc_level", "", ("positions", "reduced index")),
        (SER + ".divmod", "", ("quotient", "remainder")),
        (SER + ".rdivmod", "", ("quotient", "remainder")),
    ]:
        for i, label in enumerate(labels):
            key = f"{name}({param})[{i}]"
            c.target(
                key,
                name,
                "field",
                "results",
                name,
                f"Check the {label} against the companion outputs. " + c[name].question,
                parameter=param.split("=")[0],
                value=label,
                evidence="tuple contract",
            )
            rows.append((name, key, "Returns", i, label, "", param))
    for attr, fields in c.info.pop("xport_fields").items():
        name = SAS_READERS["xport"] + "." + attr
        item = name + "[key]" if attr == "fields" else name
        for field in fields:
            key = f"{item}[{field!r}]"
            c.target(
                key,
                name,
                "mapping field",
                "results",
                name,
                f"Compare the XPORT metadata field `{field}` with the input record. Check padding, decoding and missing values.",
                value=field,
                scope="observed",
                evidence="XPORT metadata",
            )
            rows.append((name, key, "Mapping", "", field, "", "xport"))
    c.csv(
        "interfaces/results.csv",
        "symbol contract category position field declaration condition",
        rows,
    )
    for owner in ("pandas.Timestamp", SER + ".dt"):
        name = owner + ".isocalendar"
        for field in (
            "year",
            "week",
            "weekday" if owner == "pandas.Timestamp" else "day",
        ):
            key = f"{name}().{field}"
            c.target(
                key,
                name,
                "result member",
                "results",
                name,
                "Check ISO year, week and day against a Gregorian date near New Year. Include a leap week.",
                value=field,
                evidence="calendar fields",
            )
    for p in (
        "days",
        "hours",
        "minutes",
        "seconds",
        "milliseconds",
        "microseconds",
        "nanoseconds",
    ):
        for name in (
            "pandas.Timedelta.components",
            SER + ".dt.components",
            "pandas.TimedeltaIndex.components",
        ):
            if name in c.entries:
                c.target(
                    name + "." + p,
                    name,
                    "result member",
                    "results",
                    name,
                    "Reconstruct the signed duration from all components and check the remainder at each unit boundary.",
                    value=p,
                    evidence="duration fields",
                )


def dependent(c):
    conditions = [
        ("read_excel", "sheet_name=None", "DataFrame"),
        *(
            (
                f"{kind}.str.{operation}",
                "expand=True",
                "DataFrame"
                if kind == "Series" or operation == "extract"
                else "MultiIndex",
            )
            for kind in ("Series", "Index", "CategoricalIndex")
            for operation in ("split", "rsplit", "extract", "partition", "rpartition")
        ),
        ("DataFrame.rolling", "win_type=...", "api.typing.Window"),
        ("Series.rolling", "win_type=...", "api.typing.Window"),
    ]
    for form, readers in (
        ("chunksize=...", CHUNK_READERS),
        ("iterator=True", ITERABLE_READERS),
    ):
        conditions.extend(
            (name.removeprefix("pandas."), form, provider.removeprefix("pandas."))
            for name, provider in readers.items()
        )
    rows = []
    for owner, form, result in conditions:
        name = "pandas." + owner
        target = "pandas." + result
        param, _, value = form.partition("=")
        key = f"{name}({form})"
        if target not in c.entries:
            raise ValueError(("Unknown result", target))
        relation = "result"
        if owner.startswith("read_sql"):
            relation = "iterator element"
        elif owner == "read_excel":
            relation = "mapping value"
        text = (
            f"Check the {relation} type and the return on omission. " + c[name].question
        )
        if result == "MultiIndex" and owner.endswith("partition"):
            text = "Compare the levels with Python string partitioning in each direction, including a missing separator and a missing input."
        elif result == "MultiIndex" and form == "expand=True":
            text = "Compare splitting into several levels with a single output field. Check the index type, missing values and padding for unequal lengths."
        if key in c.targets:
            t = c.targets[key]
            t.target = target
            t.question = text
        else:
            c.target(
                key,
                name,
                "conditional return",
                "results",
                name,
                text,
                parameter=param,
                value=value,
                target=target,
                evidence="conditional result",
            )
        rows.append((name, key, relation, target))
    name = "pandas.read_sas"
    for fmt, target in SAS_READERS.items():
        for behavior in ("iterator=True", "chunksize=..."):
            key = f"{name}(format={fmt!r}, {behavior})"
            c.target(
                key,
                name,
                "conditional return",
                "results",
                name,
                "Compare the reader returned by an explicit format with filename inference. Check chunk boundaries, the final partial read and closure on early exit.",
                parameter="format",
                value=repr(fmt),
                target=target,
                evidence="format and iteration",
            )
            rows.append((name, key, "result", target))
    c.csv("interfaces/conditions.csv", "symbol contract relation target", rows)


def collect(c):
    for e in c.entries.values():
        e.question = question(e)
    modes(c)
    indexing(c)
    fields(c)
    dependent(c)
