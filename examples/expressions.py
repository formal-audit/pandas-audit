"""Probe the registered expression syntax using only the fixed cases in this file."""

from __future__ import annotations

import csv
import sys
import warnings
from itertools import product

import pandas as pd
from pandas.core.computation import ops, scope
from pandas.core.computation.engines import ENGINES
from pandas.core.computation.expr import PARSERS

FIELDS = "symbol contract parameter family token parser engine outcome result warnings example"


def cases():
    """Associate each expression with an operator, function or resolver rule."""
    owner = "pandas.eval"
    for operation in ops.ARITH_OPS_SYMS:
        yield owner, "arithmetic", operation, f"x {operation} y"
    for operation in ops.CMP_OPS_SYMS:
        yield owner, "comparison", operation, f"x {operation} y"
    for operation in ops.BOOL_OPS_SYMS:
        yield owner, "boolean", operation, f"a {operation} b"
    for operation in ops.UNARY_OPS_SYMS:
        argument = "a" if operation in {"~", "not"} else "x"
        yield owner, "unary", operation, f"{operation} {argument}"
    for name in ops.MATHOPS:
        args = {"arctan2": "x, y", "arccosh": "x + 1"}.get(name, "x")
        yield owner, "math", name, f"{name}({args})"
    for name in scope.DEFAULT_GLOBALS:
        sample = {
            "Timestamp": "Timestamp('2024-02-29')",
            "datetime": "datetime(2024, 2, 29)",
            "list": "list([1, 2])",
            "tuple": "tuple([1, 2])",
            "inf": "x < inf",
            "Inf": "x < Inf",
            "True": "a == True",
            "False": "a == False",
        }[name]
        yield owner, "default name", name, sample

    for owner, forms in {
        "pandas.eval": [
            ("chained comparison", "0 < x < 1"),
            ("subscript", "x[1]"),
            ("attribute", "x.index"),
        ],
        "pandas.DataFrame.eval": [
            ("column", "x + y"),
            ("assignment", "z = x + y"),
            ("multiple assignments", "z = x + y\nw = z / 2"),
            ("external name", "x + @limit"),
            ("quoted name", "`two words` + y"),
        ],
        "pandas.DataFrame.query": [
            ("index", "index > 0"),
            ("external name", "x > @limit"),
            ("quoted name", "`two words` > y"),
            ("membership", "x in [0.25, 0.75]"),
            ("chained comparison", "0.25 <= x < 0.75"),
            ("precedence", "x > 0.25 & y < 1"),
        ],
    }.items():
        for form, expression in forms:
            yield owner, "syntax", form, expression


def run():
    x = pd.Series([0.25, 0.5, 0.75])
    y = pd.Series([0.5, 0.25, 1.0])
    frame = pd.DataFrame({"x": x, "y": y, "two words": x})
    variables = {"x": x, "y": y, "a": x > 0.25, "b": y < 1, "limit": 0.5}
    actions = {
        "pandas.eval": pd.eval,
        "pandas.DataFrame.eval": frame.eval,
        "pandas.DataFrame.query": frame.query,
    }
    for owner, family, token, expr in cases():
        contract = f"{owner}({expr!r})"
        for parser, engine in product(sorted(PARSERS), sorted(ENGINES)):
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter("always")
                try:
                    result = actions[owner](
                        expr,
                        engine=engine,
                        parser=parser,
                        local_dict=variables,
                        global_dict={},
                    )
                except (
                    TypeError,
                    ValueError,
                    NotImplementedError,
                    SyntaxError,
                    AttributeError,
                    KeyError,
                    NameError,
                ) as exc:
                    status = "rejected"
                    detail = type(exc).__name__
                else:
                    status = "returned"
                    detail = type(result).__name__
                    if isinstance(result, pd.Series):
                        detail += "[" + str(result.dtype) + "]"
            notices = " ".join(sorted({w.category.__name__ for w in caught}))
            yield (
                owner,
                contract,
                "expr",
                family,
                token,
                parser,
                engine,
                status,
                detail,
                notices,
                "examples/expressions.py",
            )


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(FIELDS.split())
    writer.writerows(run())
