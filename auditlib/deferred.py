"""Connect attributes deferred by pandas.col to their evaluation providers."""

from __future__ import annotations

from collections import defaultdict

from .routes import DF, EXPR, QCUT, SER


def question(path, providers):
    if len(providers) > 1:
        return "Compare direct and deferred access with unique and repeated column labels. Check which receiver supplies the operation and how the result aligns with the frame."
    if providers[0].startswith(DF + "."):
        return "Use duplicate column labels so selection yields a frame. Compare with direct DataFrame access and check what happens with a unique label."
    if "." in path:
        return "Build the expression before choosing a dtype. Compare with direct accessor use, including missing values and a dtype that rejects the accessor."
    return "Evaluate on a frame with a unique column label. Compare with direct Series access and repeat after changing the column values and index."


def collect(c):
    import pandas as pd

    providers = defaultdict(list)
    for e in c.entries.values():
        if not e.public or e.leaf.startswith("_"):
            continue
        for receiver in (SER, DF):
            if e.owner == receiver or e.owner.startswith(receiver + "."):
                providers[e.symbol.removeprefix(receiver + ".")].append(e.symbol)

    rows = []
    expression = pd.col("x")
    alternatives = {}
    for path, names in sorted(providers.items()):
        contract = EXPR + "." + path
        names.sort(key=lambda name: name.startswith(DF + "."))
        if contract in c.entries:
            binding = contract
        else:
            observed = expression
            for part in path.split("."):
                observed = getattr(observed, part)
            if not isinstance(observed, pd.api.typing.Expression):
                raise ValueError("Unexpected column attribute " + path)
            binding = EXPR + ".__getattr__"
            if "." in path:
                section = "Accessor / " + path.partition(".")[0]
            elif len(names) > 1:
                section = "Series or DataFrame"
            elif names[0].startswith(DF + "."):
                section = "DataFrame selection"
            else:
                section = "Series selection"
            c.target(
                contract,
                EXPR,
                "deferred member",
                "deferred",
                section,
                question(path, names),
                scope="protocol",
                target=names[0],
                reference=c["pandas.col"].reference,
                source=c[binding].source,
                evidence="column expression attribute",
            )
            alternatives[contract] = names[1:]
        for name in names:
            receiver = SER if name.startswith(SER + ".") else DF
            rows.append((EXPR, contract, receiver, name, binding, c[binding].source))

    if not isinstance(pd.qcut(expression, 2), pd.api.typing.Expression):
        raise TypeError("Missing deferred qcut")
    c.target(
        QCUT,
        "pandas.qcut",
        "deferred call",
        "deferred",
        "Quantile bins",
        "Pass a column expression to qcut before assigning the result. Compare with explicit quantiles on the evaluated column, including ties and missing data.",
        scope="protocol",
        parameter="x",
        target="pandas.qcut",
        source=c["pandas.qcut"].source,
        evidence="column expression input",
    )
    rows.append(
        (
            "pandas.qcut",
            QCUT,
            EXPR,
            "pandas.qcut",
            "pandas.qcut",
            c["pandas.qcut"].source,
        )
    )
    c.info["deferred_alternatives"] = alternatives
    c.csv(
        "interfaces/deferred.csv",
        "symbol contract receiver provider binding source",
        rows,
    )
