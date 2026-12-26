"""Locate public instance fields that depend on constructor or method branches."""

from __future__ import annotations

import ast
import inspect


def declarations(node):
    """Read class annotations and writes through the receiver of each method."""
    for statement in node.body:
        if isinstance(statement, ast.AnnAssign) and isinstance(
            statement.target, ast.Name
        ):
            yield statement.target.id, "annotation", statement.lineno
        if not isinstance(statement, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        pos = statement.args.posonlyargs + statement.args.args
        if not pos or pos[0].arg != "self":
            continue
        for target in ast.walk(statement):
            if (
                isinstance(target, ast.Attribute)
                and isinstance(target.ctx, ast.Store)
                and isinstance(target.value, ast.Name)
                and target.value.id == "self"
            ):
                yield target.attr, statement.name, target.lineno


def collect(c, index):
    rows = []
    declarations_by_class = {}
    owners = [
        e
        for e in c.entries.values()
        if e.public
        and e.kind in {"class", "accessor", "type alias", "exception"}
        and inspect.isclass(e.obj)
    ]
    for e in sorted(owners, key=lambda item: (bool(item.alias), item.symbol)):
        for base in e.obj.__mro__:
            cls = index.cls_name(base)
            src = index.defs.get(cls, "")
            node = index.nodes.get(src)
            if not isinstance(node, ast.ClassDef):
                continue
            if cls not in declarations_by_class:
                declarations_by_class[cls] = sorted(
                    declarations(node), key=lambda item: item[2]
                )
            for name, method, line in declarations_by_class[cls]:
                if name.startswith("_"):
                    continue
                symbol = e.symbol + "." + name
                location = src.partition("#")[0] + f"#L{line}"
                field = c.entries.get(symbol)
                if field is None:
                    field = c.add(
                        symbol,
                        "assignment",
                        owner=e.symbol,
                        module=e.module,
                        scope="observed",
                        kind="attribute",
                        base_class=cls,
                        availability="conditional",
                        parent=e.obj,
                        source=location,
                        progress=symbol,
                    )
                    if (
                        e.alias
                        and (other := c.entries.get(e.alias + "." + name))
                        and other.public
                    ):
                        field.alias = other.symbol
                        field.progress = other.progress
                elif (
                    field.availability == "instance"
                    and "assignment" not in field.origins
                ):
                    field.origins.add("assignment")
                    field.source = location
                    field.base_class = cls
                rows.append(
                    (symbol, e.symbol, name, cls, method, location, field.availability)
                )
    c.csv(
        "interfaces/assignments.csv",
        "symbol owner name declaring_class method source availability",
        rows,
    )
    c.csv(
        "interfaces/aliases.csv",
        "symbol target progress",
        ((e.symbol, e.alias, e.progress) for e in c.entries.values() if e.alias),
    )
    c.csv(
        "interfaces/members.csv",
        "owner name kind scope origin declaring_class resolution",
        (
            (e.owner, e.leaf, e.kind, e.scope, e.origin, e.base_class, e.availability)
            for e in c.entries.values()
            if e.owner
        ),
    )
