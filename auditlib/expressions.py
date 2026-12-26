"""Map pandas expression operators, functions, names and frame resolvers."""

from __future__ import annotations

RULES = {
    "arithmetic": (
        "ops.ARITH_OPS_SYMS",
        "Compare with elementwise arithmetic on misaligned inputs. Check dtype changes, division rules and the order of labels.",
    ),
    "comparison": (
        "ops.CMP_OPS_SYMS",
        "Compare the mask with direct comparisons or explicit membership. Check missing operands, repeated labels and operand order.",
    ),
    "boolean": (
        "ops.BOOL_OPS_SYMS",
        "Compare elementwise truth tables. Check precedence, parentheses and nullable operands across parsers.",
    ),
    "unary": (
        "ops.UNARY_OPS_SYMS",
        "Compare the elementwise operation with the direct Python or pandas operator. Check signs, integer bounds and missing values.",
    ),
    "math": (
        "ops.MATHOPS",
        "Check input domains, boundary values, dtype promotion and label preservation against the corresponding array function.",
    ),
    "default name": (
        "scope.DEFAULT_GLOBALS",
        "Verify lookup with default, local and shadowing names. Inspect the resulting type, vectorization and engine restrictions.",
    ),
    "syntax": (
        "",
        "Compare the frame or mask with an explicit operation. Vary column names, external variables and index labels. Check alignment and mutation.",
    ),
}


def collect(c):
    from examples import expressions

    index = c.info["index"]
    for owner, family, token, expr in expressions.cases():
        rule, question = RULES[family]
        source = (
            index.assign["pandas.core.computation." + rule] if rule else c[owner].source
        )
        c.target(
            f"{owner}({expr!r})",
            owner,
            "expression",
            "expressions",
            owner + " / " + family,
            question,
            parameter="expr",
            value=repr(expr),
            source=source,
            evidence=rule or token,
        )
    observations = list(expressions.run())
    for row in observations:
        if row[1] not in c.targets:
            raise ValueError(row[1])
    c.csv("interfaces/expressions.csv", expressions.FIELDS, observations)
