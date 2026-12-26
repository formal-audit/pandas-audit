"""Connect call signatures, declared alternatives and return descriptions to owners."""

from __future__ import annotations

import ast
import inspect
import re
from collections import defaultdict
from functools import lru_cache

from .locations import code_object
from .model import clean
from .routes import PRODUCERS

EMPTY = inspect.Parameter.empty
CALLABLES = {"method", "function", "class", "exception"}
BINARY_VALUES = {"True", "False"}


def plain(value):
    if value is EMPTY:
        return ""
    if isinstance(value, str):
        return clean(value)
    if inspect.isclass(value):
        return (
            value.__name__
            if value.__module__ == "builtins"
            else value.__module__ + "." + value.__qualname__
        )
    return clean(value)


def default(value):
    return "" if value is EMPTY else clean(repr(value))


def parameters(value):
    return [
        x.strip().lstrip("*")
        for x in re.split(r",\s*", value)
        if x.strip().lstrip("*").isidentifier()
    ]


def literal_options(expr, aliases, seen=()):
    """Only expand top-level alternatives. A literal inside a callback is not a selector."""
    if isinstance(expr, ast.BinOp) and isinstance(expr.op, ast.BitOr):
        yield from literal_options(expr.left, aliases, seen)
        yield from literal_options(expr.right, aliases, seen)
    elif isinstance(expr, ast.Name) and expr.id in aliases and expr.id not in seen:
        yield from literal_options(aliases[expr.id], aliases, (*seen, expr.id))
    elif isinstance(expr, ast.Name) and expr.id == "bool":
        yield "True"
        yield "False"
    elif isinstance(expr, ast.Subscript):
        inner = expr.slice.elts if isinstance(expr.slice, ast.Tuple) else (expr.slice,)
        head = ast.unparse(expr.value).split(".")[-1]
        if head == "Literal":
            for v in inner:
                try:
                    val = ast.literal_eval(v)
                except (ValueError, SyntaxError):
                    continue
                if isinstance(val, (int, float, str, bool)) or val is None:
                    yield repr(val)
        elif head in {"Union", "Optional"}:
            for node in inner:
                yield from literal_options(node, aliases, seen)
    elif isinstance(expr, ast.Constant) and expr.value is None:
        yield "None"


def manual_options(decl):
    norm = decl.translate(str.maketrans("‘’“”", "''\"\""))
    if re.search(r"^(?:boolean|bool)\b", norm, re.IGNORECASE) and "ndarray" not in norm:
        yield from ("True", "False")
    for word in re.findall(
        r"""['"]([a-zA-Z0-9_+./:-]+)['"]""", norm.partition(", default")[0]
    ):
        yield repr(word)
    groups = re.findall(r"\{([^{}]+)\}", norm)
    if not groups and re.match(r"^['\"]", norm):
        groups = [norm.partition(", default")[0]]
    for group in groups:
        if ":" in group and "'" not in group:
            continue
        for s in re.split(r",\s*|\s+or\s+", group):
            s = s.strip().removeprefix("or ").removeprefix("default ")
            if not s:
                continue
            if s[0] in "'\"":
                word = s.split(" (")[0].strip("'\"")
                if (
                    word
                    and "(" not in word
                    and len(word) < 55
                    and not re.search(r"['\"]\s+\w", word)
                ):
                    for variant in re.split(r"""['"]/['"]""", word):
                        yield repr(variant)
            elif s in {"None", "False", "True"} or re.fullmatch(r"-?\d+", s):
                yield s
            elif match := re.fullmatch(r"(index|columns)\s*\(([01])\)", s):
                yield repr(match[1])
                yield match[2]


def declared(obj, headings="Parameters|Other Parameters"):
    """Extract parameter names and type labels from the runtime Parameters sections."""
    doc = inspect.getdoc(obj) or ""
    for section in re.split(r"(?m)^(?:" + headings + r")\n-{3,}\s*\n", doc)[1:]:
        text = re.split(r"(?m)^[A-Z][^\n]*\n-{3,}\s*$", section, maxsplit=1)[0]
        for group, annotation in re.findall(
            r"(?m)^([*\w]+(?:,\s*[*\w]+)*)\s*:[ \t]*([^\n]+)", text
        ):
            for name in parameters(group):
                yield name, clean(annotation)


def source_choices(node, keys):
    """Record direct comparisons separately since they can reject a value."""
    if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        return
    for expr in ast.walk(node):
        if not isinstance(expr, ast.Compare) or len(expr.ops) != 1:
            continue
        arg = expr.left
        if not isinstance(arg, ast.Name) or arg.id not in keys:
            continue
        test = expr.comparators[0]
        values = (
            test.elts if isinstance(test, (ast.List, ast.Set, ast.Tuple)) else (test,)
        )
        for v in values:
            if (
                isinstance(v, ast.Constant)
                and isinstance(v.value, str)
                and len(v.value) < 80
            ):
                yield arg.id, repr(v.value), type(expr.ops[0]).__name__, expr.lineno


def declarations(index, e, provider):
    keys = [provider]
    obj = code_object(e.obj)
    if inspect.isclass(obj):
        stem = index.cls_name(obj)
        keys.extend([stem + ".__new__", stem + ".__init__"])
    if e.source:
        path = e.source.split("#")[0]
        if path.endswith(".pyx") and e.owner:
            key = (
                path[:-4].replace("/", ".") + "." + index.c[e.owner].leaf + "." + e.leaf
            )
            keys.append(key)
    for key in dict.fromkeys(keys):
        for pos, n in index.overloads.get(key, ()):
            args = ast.unparse(n.args)
            annotation = ast.unparse(n.returns) if n.returns else ""
            yield (
                pos,
                "(" + args + ")" + (" -> " + annotation if annotation else ""),
                annotation,
                n,
            )


def collect(c):
    index = c.info["index"]
    fields = c.info["fields"]
    aliases = {
        key.split(".")[-1]: index.nodes[pos].value
        for key, pos in index.assign.items()
        if key.startswith("pandas._typing.")
        and isinstance(index.nodes.get(pos), ast.AnnAssign)
    }

    @lru_cache(None)
    def expand(annotation):
        if not annotation:
            return ()
        try:
            result = list(
                literal_options(ast.parse(annotation, mode="eval").body, aliases)
            )
        except (SyntaxError, ValueError):
            return ()
        return tuple(dict.fromkeys(result))

    choices = defaultdict(set)
    callbacks = defaultdict(set)
    retlist, docs, exceptions, comparisons = [], [], [], []
    calls = list(c.info["manual_calls"])
    positions, overloads, opaque, outputs, literals, values = [], [], [], [], [], []
    docstrings = []
    by_symbol = defaultdict(set)
    observed_calls = {}
    for e in c.entries.values():
        symbol = e.symbol
        if e.progress != symbol:
            continue
        provider = c.info["locations"][symbol][1]
        if e.kind in {"type alias", "data", "attribute"} and not e.owner:
            if e.kind == "type alias":
                node = index.nodes.get(e.source)
                if isinstance(node, ast.AnnAssign):
                    for value in expand(ast.unparse(node.value)):
                        literals.append((symbol, "", value, e.source))
                declaration = plain(e.obj)
            elif symbol == "pandas.options":
                declaration = "pandas options registry"
            elif symbol == "pandas.IndexSlice":
                declaration = "index slice builder"
            elif isinstance(e.obj, set):
                declaration = "{" + ", ".join(sorted(map(repr, e.obj))) + "}"
            else:
                declaration = clean(repr(e.obj))
            values.append((symbol, declaration, e.source))
        if e.availability == "unresolved":
            continue
        obj = e.obj
        if e.kind == "accessor" and e.leaf == "plot":
            obj = obj.__call__
        if e.kind in CALLABLES or e.kind == "accessor" and e.leaf == "plot":
            try:
                sig = inspect.signature(obj)
            except (ValueError, TypeError):
                opaque.append((symbol, e.source, "manual" if e.role else "provider"))
            else:
                signature = clean(sig)
                calls.append((symbol, "runtime", signature, e.source))
                observed_calls[symbol] = signature
                if sig.return_annotation is not EMPTY:
                    outputs.append(
                        (symbol, "annotation", plain(sig.return_annotation), e.source)
                    )
                for i, p in enumerate(sig.parameters.values(), 1):
                    ann = plain(p.annotation)
                    positions.append(
                        (symbol, i, p.name, p.kind.name, default(p.default), ann)
                    )
                    if p.name in ("self", "cls"):
                        continue
                    by_symbol[symbol].add(p.name)
                    for val in expand(ann):
                        literals.append((symbol, p.name, val, e.source))
                        if val != "None" or val == default(p.default):
                            choices[symbol, p.name, val].add("annotation")
                    if type(p.default) is bool:
                        for val in BINARY_VALUES:
                            choices[symbol, p.name, val].add("boolean default")
                    if re.search(r"\b(Callable|AggFuncType)\b", ann) and not re.match(
                        r"^(?:dict|Mapping|list|Sequence)\[", ann
                    ):
                        callbacks[symbol, p.name].add("annotation")
                node = index.nodes.get(e.source)
                for param, value, op, i in source_choices(node, by_symbol[symbol]):
                    comparisons.append(
                        (symbol, param, value, op, e.source.split("#")[0] + f"#L{i}")
                    )
        if e.kind in CALLABLES:
            for pos, signature, ret, node in declarations(index, e, provider):
                overloads.append((symbol, signature, ret, pos))
                for arg in (
                    *node.args.posonlyargs,
                    *node.args.args,
                    *node.args.kwonlyargs,
                ):
                    if arg.annotation and arg.arg in by_symbol[symbol]:
                        for val in expand(ast.unparse(arg.annotation)):
                            literals.append((symbol, arg.arg, val, pos))
                            if val != "None":
                                choices[symbol, arg.arg, val].add("declaration")
        if e.public and (
            e.kind in CALLABLES or e.kind == "accessor" and e.leaf == "plot"
        ):
            headings = "Parameters|Other Parameters"
            if symbol == "pandas.Grouper" or symbol in {
                "pandas.DataFrame.plot",
                "pandas.Series.plot",
                "pandas.DataFrame.plot.__call__",
                "pandas.Series.plot.__call__",
                "pandas.plotting.PlotAccessor.__call__",
            }:
                headings += "|Attributes"
            for param, annotation in declared(obj, headings):
                docstrings.append((symbol, param, annotation, e.source))
                for val in manual_options(annotation):
                    if (symbol, param, val) not in choices:
                        choices[symbol, param, val].add("docstring")
                if re.search(
                    r"\b(callable|function|func)\b", annotation, re.IGNORECASE
                ):
                    callbacks[symbol, param].add("docstring")
        for category, group, decl in fields.get(symbol, ()):
            if category in {"Parameters", "Other Parameters"}:
                for param in parameters(group):
                    docs.append((symbol, param, decl, e.reference))
                    for val in manual_options(decl):
                        choices[symbol, param, val].add("manual")
                    if re.search(r"\b(callable|function|func)\b", decl, re.IGNORECASE):
                        callbacks[symbol, param].add("manual")
            elif category in {"Returns", "Yields"}:
                retlist.append((symbol, category, group, decl, e.reference))
            elif category in {"Raises", "Warns"}:
                exceptions.append((symbol, category, group, decl, e.reference))
        if e.kind in {"property", "attribute"}:
            f = code_object(e.obj)
            if inspect.isfunction(f):
                s = inspect.signature(f)
                if s.return_annotation is not EMPTY:
                    outputs.append(
                        (symbol, "getter", plain(s.return_annotation), e.source)
                    )

    for name, param, value in c.info["alternatives"]:
        choices[name, param, value].add("manual list")
    producers = [
        (sym, target)
        for sym, target in PRODUCERS.items()
        if sym in c.entries and target in c.entries and sym != target
    ]
    c.info.update(
        choices=choices,
        callbacks=callbacks,
        returns=retlist,
        parameters=by_symbol,
        signatures=observed_calls,
    )
    c.csv(
        "interfaces/positions.csv",
        "symbol position parameter kind default annotation",
        positions,
        ordered=True,
    )
    c.csv(
        "interfaces/docstrings.csv", "symbol parameter declaration source", docstrings
    )
    c.csv("interfaces/calls.csv", "symbol form signature evidence", calls)
    c.csv("interfaces/values.csv", "symbol value source", values)
    c.csv("interfaces/overloads.csv", "symbol signature returns source", overloads)
    c.csv("interfaces/literals.csv", "symbol parameter value source", literals)
    c.csv("interfaces/opaque.csv", "symbol source fallback", opaque)
    c.csv(
        "interfaces/parameters.csv",
        "symbol parameter declaration reference",
        docs,
        ordered=True,
    )
    c.csv(
        "interfaces/returns.csv",
        "symbol category field declaration reference",
        retlist,
        ordered=True,
    )
    c.csv("interfaces/result-types.csv", "symbol form declaration source", outputs)
    c.csv("interfaces/producers.csv", "symbol target", producers)
    c.csv(
        "interfaces/exceptions.csv",
        "symbol category name declaration reference",
        exceptions,
    )
    c.csv(
        "interfaces/comparisons.csv",
        "symbol parameter value comparison source",
        comparisons,
    )
    c.csv(
        "interfaces/callbacks.csv",
        "symbol parameter evidence",
        ((symbol, p, " ".join(sorted(src))) for (symbol, p), src in callbacks.items()),
    )
