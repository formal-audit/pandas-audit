"""The extension test classes and fixture contracts offered to array authors."""

from __future__ import annotations

import ast
import inspect

from .model import DOCS

ROOT = "pandas.tests.extension"
BASE = ROOT + ".base"
FIXTURES = ROOT + ".conftest"
GUIDE = DOCS + "development/extending.html#testing-extension-arrays"
MODULES = {
    BASE: "extension tests",
    FIXTURES: "extension fixtures",
    ROOT: "extension tests",
    "pandas.tests": "visible",
}

# Subclasses supply these decisions when their dtype has different semantics.
HOOKS = {
    "_supports_reduction",
    "_supports_accumulation",
    "_get_expected_reduction_dtype",
    "_get_expected_exception",
    "_cast_pointwise_result",
    "_honors_copy_keyword",
    "_combine_le_expected_dtype",
    "_construct_for_combine_add",
    "_compare_other",
}


def sources(path):
    return (
        path
        in {
            "pandas/tests/__init__.py",
            "pandas/tests/extension/__init__.py",
            "pandas/tests/extension/conftest.py",
        }
        or path.startswith("pandas/tests/extension/base/")
        and path.endswith(".py")
    )


def share_inherited(c):
    """Give a test inherited through the combined suite its defining review."""
    for e in c.entries.values():
        if e.module != BASE or not e.owner or not e.base_class:
            continue
        parent = BASE + "." + e.base_class.rpartition(".")[2]
        if parent == e.owner or parent not in c.entries:
            continue
        primary = c.entries.get(parent + "." + e.leaf)
        if primary and primary.base_class == e.base_class:
            e.alias = e.progress = primary.symbol


def role(e, index):
    if e.kind == "module":
        return "namespace"
    if e.kind == "class":
        return "suite"
    if e.module == FIXTURES:
        node = index.nodes[e.source]
        if any(
            isinstance(stmt, ast.Raise)
            and isinstance(stmt.exc, ast.Name)
            and stmt.exc.id == "NotImplementedError"
            for stmt in node.body
        ):
            return "required fixture"
        return "fixture"
    if hasattr(e.obj, "_fixture_function_marker"):
        return "class fixture"
    if e.leaf.startswith("test_"):
        return "test"
    return "customization"


def direct_parameters(obj):
    """A parametrize marker may supply a value that shadows a fixture."""
    names = set()
    for mark in getattr(obj, "pytestmark", ()):
        if mark.name != "parametrize":
            continue
        args = mark.args[0] if mark.args else mark.kwargs["argnames"]
        keys = args.replace(",", " ").split() if isinstance(args, str) else args
        indirect = mark.kwargs.get("indirect", False)
        if indirect is not True:
            names.update(k for k in keys if not indirect or k not in indirect)
    return names


def collect(c):
    rows = []
    defined = {
        e.leaf
        for e in c.entries.values()
        if e.module == FIXTURES and e.kind == "function" and e.public
    }
    for e in c.entries.values():
        if not e.module.startswith(ROOT) or not e.public:
            continue
        e.reference = GUIDE
        purpose = role(e, c.info["index"])
        params = {}
        if e.kind in {"method", "function"}:
            params = {
                k: p
                for k, p in inspect.signature(e.obj).parameters.items()
                if k != "self"
            }
        supplied = direct_parameters(e.obj) if purpose == "test" else set()
        requested = [
            name
            for name, p in params.items()
            if name not in supplied
            and name != "request"
            and p.default is p.empty
            and p.kind in (p.POSITIONAL_OR_KEYWORD, p.KEYWORD_ONLY)
        ]
        inputs, local = [], []
        if purpose in {"test", "class fixture", "fixture", "required fixture"}:
            for name in requested:
                field = c.entries.get(e.owner + "." + name)
                if field and hasattr(field.obj, "_fixture_function_marker"):
                    local.append(name)
                elif name in defined:
                    inputs.append(name)
                else:
                    raise ValueError("Unknown fixture " + e.symbol + "." + name)
        e.origins.add("extension-test")
        if purpose == "required fixture":
            e.origins.add("required")
        rows.append(
            (
                e.symbol,
                purpose,
                " ".join(params),
                " ".join(inputs),
                " ".join(local),
                " ".join(sorted(supplied)),
                e.base_class or e.module,
                e.progress,
                e.source,
            )
        )
    c.csv(
        "interfaces/extension-tests.csv",
        "symbol role parameters fixture_names class_fixtures parametrized provider progress source",
        rows,
    )


REQUIRED = {
    "dtype": "Provide an ExtensionDtype instance and check that its name, scalar type, missing value and array class agree.",
    "data": "Build a representative array for this dtype. Start with distinct valid values and verify that operations leave the fixture reusable.",
    "data_for_twos": "Supply a constant array of twos for division and remainder tests. Verify the skip condition for dtypes without divmod.",
    "data_missing": "Put a missing value before a valid scalar. Check both the mask and the representation of the missing scalar.",
    "data_for_sorting": "Supply values in middle, high and low order. Verify expected ties for boolean data and the ascending permutation.",
    "data_missing_for_sorting": "Place a missing value between a higher and a lower scalar. Compare both missing-value positions after sorting.",
    "data_for_grouping": "Provide repeated and missing group labels in the expected order. Check the boolean tie case and verify the resulting codes.",
}


def question(e):
    if e.kind == "module":
        return "Import the extension testing helpers in an isolated pytest environment. Check which test classes and fixtures a third-party array can use."
    if e.module == FIXTURES:
        if "required" in e.origins:
            return REQUIRED[e.leaf]
        return "Inspect the fixture default, parameters and dependent fixtures. Check whether a custom dtype requires an override and whether repeated cases share state."
    if e.leaf == "ExtensionTests":
        return "Collect the inherited tests on a concrete subclass. Compare the collected methods with the individual base classes and inspect fixture and method resolution."
    if e.kind == "class":
        return "Subclass this suite with a concrete extension dtype. Check fixture lookup, required overrides and skip conditions before interpreting pytest results."
    if e.leaf.startswith("test_"):
        return "Run the inherited test for a concrete extension dtype. Check its fixture assumptions, expected result or exception and any conditions that skip the case."
    return "Compare the inherited behavior with a custom override. Check which tests use the value and which dtype or operation determines the expectation."
