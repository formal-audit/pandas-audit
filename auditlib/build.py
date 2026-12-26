"""Assemble the audit map in memory from the checked release inputs."""

from __future__ import annotations

from .model import Catalog


def generate(src, manual):
    from . import (
        behavior,
        contracts,
        coverage,
        deferred,
        examples,
        expressions,
        extension_tests,
        forwarding,
        implementation,
        intermediates,
        ledger,
        locations,
        native,
        protocols,
        reference,
        registries,
        render,
        sources,
        surface,
        usage,
    )

    c = Catalog(src)
    reference.collect(c, manual)
    for step in (
        surface,
        implementation,
        locations,
        extension_tests,
        coverage,
        usage,
        contracts,
        forwarding,
        registries,
        native,
        behavior,
        deferred,
        protocols,
        intermediates,
        expressions,
        examples,
        render,
        sources,
        ledger,
    ):
        step.collect(c)
        if c.alerts:
            raise ValueError(dict(c.alerts))
    return c


def emit(c, directory):
    directory.mkdir(parents=True, exist_ok=False)
    for name, content in sorted(c.files.items()):
        path = directory / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8", newline="") as fh:
            fh.write(content)
