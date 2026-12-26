"""Follow public calls whose argument lists are supplied by another callable."""

from __future__ import annotations

import ast
import inspect

from .contracts import default, literal_options, plain
from .routes import DF, T


def collect(c):
    import pandas as pd
    from pandas.core.computation.engines import ENGINES
    from pandas.core.computation.expr import PARSERS
    from pandas.core.groupby.indexing import GroupByNthSelector

    choices = c.info["choices"]
    index = c.info["index"]
    rows = []

    def record(owner, condition, provider, name, kind, value, annotation, src):
        rows.append(
            (owner, condition, provider, name, kind, default(value), annotation, src)
        )
        if type(value) is bool:
            for flag in ("True", "False"):
                choices[owner, name, flag].add("forwarded default")
        if annotation:
            try:
                declared = ast.parse(annotation, mode="eval").body
            except SyntaxError:
                return
            for word in literal_options(declared, {}):
                choices[owner, name, word].add("provider annotation")

    for owner, condition, provider, func in (
        ("pandas.Grouper", "without freq", "Grouper.__init__", pd.Grouper.__init__),
        (
            "pandas.Grouper",
            "with freq",
            "TimeGrouper.__init__",
            pd.api.typing.TimeGrouper.__init__,
        ),
        (DF + ".eval", "keywords", "pandas.eval", pd.eval),
        *(
            (
                T + kind + "GroupBy.nth",
                "call",
                "GroupByNthSelector.__call__",
                GroupByNthSelector.__call__,
            )
            for kind in ("Series", "DataFrame")
        ),
    ):
        src = index.code(func)
        if not src:
            raise ValueError("Missing forwarding provider " + provider)
        for p in inspect.signature(func).parameters.values():
            if p.name in {"self", "kwargs"} or (
                owner == DF + ".eval" and p.name in {"expr", "inplace"}
            ):
                continue
            record(
                owner,
                condition,
                provider,
                p.name,
                p.kind.name,
                p.default,
                plain(p.annotation),
                src,
            )

    for owner in ("pandas.eval", DF + ".eval", DF + ".query"):
        for field, registry in (("parser", PARSERS), ("engine", ENGINES)):
            for label in registry:
                choices[owner, field, repr(label)].add("expression registry")
        choices[owner, "engine", "None"].add("engine selection")

    plot = pd.plotting.PlotAccessor
    provider = "PlotAccessor._get_call_args"
    src = index.code(plot._get_call_args)
    node = index.nodes[src]
    seen = set()
    for stmt in ast.walk(node):
        if not isinstance(stmt, ast.If) or not isinstance(stmt.test, ast.Call):
            continue
        cls = ast.unparse(stmt.test.args[-1]) if stmt.test.args else ""
        if cls not in {"ABCSeries", "ABCDataFrame"}:
            continue
        for block in stmt.body:
            if (
                not isinstance(block, ast.Assign)
                or ast.unparse(block.targets[0]) != "arg_def"
            ):
                continue
            typ = cls.removeprefix("ABC")
            seen.add(typ)
            owners = ("pandas." + typ + ".plot", T + typ + "GroupBy.plot")
            kind = "KEYWORD_ONLY" if typ == "Series" else "POSITIONAL_OR_KEYWORD"
            for element in block.value.elts:
                param, value = ast.literal_eval(element)
                loc = src.partition("#")[0] + f"#L{element.lineno}"
                for owner in owners:
                    record(owner, "matplotlib", provider, param, kind, value, "", loc)
    if seen != {"Series", "DataFrame"}:
        raise ValueError("Missing plotting argument declaration")
    c.csv(
        "interfaces/forwarded.csv",
        "symbol condition provider parameter kind default annotation source",
        rows,
    )
