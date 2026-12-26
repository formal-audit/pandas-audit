"""Tie runnable fixtures and observed selector outcomes to review targets."""

from __future__ import annotations

from .locations import location


def collect(c):
    from examples import checks, trials

    cases = list(checks.run(True))
    for name, *_ in cases:
        if name not in c.entries:
            raise ValueError(name)
    c.csv("examples/cases.csv", "symbol case profile example check", cases)
    observations = list(trials.run())
    for owner, key, param, value, fixture, status, result, notices, src in observations:
        if key not in c.targets or c.targets[key].owner != owner:
            raise ValueError(key)
    c.info["trials"] = {row[1] for row in observations}
    c.csv(
        "interfaces/trials.csv",
        "symbol contract parameter value fixture outcome result warnings example",
        observations,
    )
    rows = []
    name = "pandas.read_csv"
    file = "pandas/_libs/parsers.pyx"
    line = next(
        i
        for i, s in enumerate(
            (c.src / file).read_text(encoding="utf-8").splitlines(), 1
        )
        if s.startswith("STR_NA_VALUES =")
    )
    for token, engine, keep, missing, observed in trials.tokens():
        key = f"{name} [default NA {token!r}]"
        if key not in c.targets:
            c.target(
                key,
                name,
                "NA token",
                "missing",
                "CSV missing tokens",
                "Compare quoted and unquoted input, default recognition, explicit missing tokens and disabled NA detection. Check the resulting string dtype.",
                parameter="keep_default_na",
                value=repr(token),
                source=location(file, line),
                evidence="parser registry and trial",
            )
        rows.append((name, key, repr(token), engine, keep, missing, observed))
    c.csv(
        "interfaces/missing.csv",
        "symbol contract token engine keep_default_na missing observed",
        rows,
    )
