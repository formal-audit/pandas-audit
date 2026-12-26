"""Connect concrete return types with the public expressions that expose them."""

from __future__ import annotations

import inspect

from .model import UNKNOWN, clean
from .surface import declaring, qualified

PROTOCOLS = {
    "__call__",
    "__getitem__",
    "__setitem__",
    "__iter__",
    "__next__",
    "__getattr__",
    "__enter__",
    "__exit__",
}


def signature(raw):
    if isinstance(raw, (staticmethod, classmethod)):
        raw = raw.__func__
    if not inspect.isroutine(raw):
        return ""
    try:
        return clean(inspect.signature(raw))
    except (ValueError, TypeError):
        return ""


def observe(c, samples):
    from examples.results import results

    observations = []
    for owner, expression, variant, obj in results(samples):
        concrete = type(obj)
        for name in sorted(dir(obj)):
            if name.startswith("_") and name not in PROTOCOLS:
                continue
            raw = inspect.getattr_static(obj, name, UNKNOWN)
            if raw is UNKNOWN or (name in PROTOCOLS and raw is None):
                continue
            provider = declaring(concrete, name) or concrete
            observations.append(
                (owner, expression, variant, concrete, provider, name, signature(raw))
            )
    c.info["intermediates"] = observations
    xport = samples["pandas.io.sas.sas_xport.XportReader"]
    c.info["xport_fields"] = {
        "file_info": tuple(xport.file_info),
        "member_info": tuple(xport.member_info),
        "fields": tuple(xport.fields[0]),
    }


def prompt(owner, member):
    if owner.endswith(".set_eng_float_format"):
        return "Inspect display.float_format within an option context after selecting engineering notation. Check precision, SI prefixes, powers of ten and restoration on exit."
    if owner.endswith("IOHandles.handle"):
        return "Read a text source through the byte wrapper. Split a multibyte character across reads and compare the concatenated bytes with the requested encoding."
    if owner.endswith("SAS7BDATReader.columns"):
        return "Match this column descriptor to the source field and its position. Compare decoded and raw header text and check the byte length against the declared storage type."
    if owner.endswith(".pd_sql"):
        if member in {"run_transaction", "execute", "__enter__", "__exit__"}:
            return "Use a temporary database and a writer callback. Check connection identity, transaction boundaries, rollback on exceptions and who closes the connection."
        return "Compare the SQLite and SQLAlchemy objects supplied through a writer callback. Inspect schema, query results and backend-specific operations using an in-memory database."
    if owner.endswith(".dtype_backend"):
        return "Distinguish an omitted backend from explicit string selections. Check the default sentinel against pandas.api.extensions.no_default and the inferred column storage."
    if owner.endswith(".online"):
        if member == "mean":
            return "Prime the online mean, then supply updates in unequal batches. Compare each output with the matching suffix of a single exponentially weighted calculation. Check missing observations and the engine requirement."
        if member == "reset":
            return "After processing an update, reset the state and replay the initial batch. Compare values and row labels with a fresh online window."
        if member in {
            "agg",
            "aggregate",
            "sum",
            "std",
            "cov",
            "corr",
            "var",
            "online",
            "__iter__",
        }:
            return "Check whether this inherited operation accepts online state. Verify the documented result or rejection and the state of the next update."
        return "Inspect the window configuration before and after an update and reset. Check whether grouped and ordinary inputs retain the same metadata."
    if owner.endswith(".sp_index"):
        if member in {"lookup", "lookup_array"}:
            return "Compare positions with a dense mask of stored entries. Check gaps, run boundaries and the first and last valid positions."
        if member in {"make_union", "intersect", "equals"}:
            return "Compare stored positions with set operations on independently expanded integer and block indexes. Check empty and coincident runs."
        if member in {"to_int_index", "to_block_index"}:
            return "Convert between runs and explicit positions. Compare total length, stored positions and gaps after a round trip."
        return "Expand runs to stored positions by hand. Compare the reported extent, storage and gap metadata with the dense representation."
    if owner.endswith(".dtype"):
        return "Compare the extension wrapper with its underlying NumPy dtype. Check construction, scalar type, empty data and missing values."
    if owner.endswith(".nth"):
        return "Compare callable and bracket selection on unequal groups, negative positions and missing rows. Check the policy for dropping nulls."
    if owner.endswith(".plot"):
        return "Check callable and named plot dispatch on each group. Inspect group keys, return containers and backend arguments."
    if owner.endswith((".loc", ".iloc", ".at", ".iat")):
        if member == "__call__":
            return "Bind an axis by label and number before selection. Compare with an explicit tuple indexer and check an invalid axis."
        return "Inspect which object and axis the indexer binds. Check labels, positions and dimension changes on scalar selection."
    if owner.endswith(".get_storer"):
        if member.startswith(("read", "get_")):
            return "Compare the stored selection with an independently sliced frame or series. Check which operations accept table and fixed formats."
        if member.startswith(("write", "set_", "create_", "delete", "copy")):
            return "Use an isolated store. Check metadata, untouched keys and a fresh read after the operation, including a rejected format."
        return "Compare metadata with the stored object and key. Distinguish logical shape from physical blocks and queryable columns in each storage format."
    if owner.endswith(".groupby"):
        return "Compare the mapping with a manual partition of the index. Inspect key order, index subtype, duplicate labels and missing keys."
    if member in {"__iter__", "get_result", "close", "auto_close"}:
        return "Compare concatenated chunks with an eager read. Check exhaustion, explicit close and early termination with caller-owned and internally opened stores."
    return "Compare chunk bounds and selection metadata with an eager read. Include a partial final chunk and an empty selection."


def collect(c):
    index = c.info["index"]
    rows = []
    for owner, expr, variant, concrete, provider, member, sig in c.info.pop(
        "intermediates"
    ):
        contract = expr + "." + member
        subscription = {"__getitem__": "[key]", "__setitem__": "[key] = value"}.get(
            member
        )
        if subscription and expr + subscription in c.targets:
            contract = expr + subscription
        cls = index.cls_name(provider)
        key = cls + "." + member
        location = index.defs.get(key) or index.assign.get(key)
        relation = "member"
        if not location:
            location = index.defs.get(cls)
            relation = "declaring class"
        if not location:
            location = c[owner].source
            relation = "producer"
        if contract not in c.entries and contract not in c.targets:
            c.target(
                contract,
                owner,
                "result member",
                "intermediates",
                owner,
                prompt(owner, member),
                scope="observed",
                source=location,
                evidence="constructed result",
            )
        rows.append(
            (
                owner,
                expr,
                variant,
                qualified(concrete),
                member,
                cls,
                sig,
                contract,
                relation,
                location,
            )
        )
    c.csv(
        "interfaces/intermediates.csv",
        "symbol expression variant concrete member declaring_class signature contract relation source",
        rows,
    )
