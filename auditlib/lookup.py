"""Offline lookup, evidence joins and checkbox progress for the pandas map."""

from __future__ import annotations

import csv
import difflib
import re
from collections import defaultdict

from .model import GITHUB, PUBLIC_SCOPES, ROOT, read
from .pages import code
from .routes import (
    COLUMN,
    EXCHANGE,
    EXPR,
    FLOAT_FORMAT,
    PRODUCERS,
    QCUT,
    SAS,
    SAS_READERS,
    TABLE_ITERATOR,
    paths,
)

CALLABLE = {"function", "class", "method", "exception"}
PUBLIC = frozenset(PUBLIC_SCOPES)
CHECK = re.compile(r'^- \[([ xX])\] <a id="([^"]+)"></a>', re.MULTILINE)


def states(body):
    found = {}
    for state, anchor in CHECK.findall(body):
        if anchor in found:
            raise ValueError("Duplicate checkbox " + anchor)
        found[anchor] = state != " "
    return found


def key(row):
    return row.get("contract") or row["symbol"]


def path(row):
    return row["page"] + "#" + row["anchor"]


def tables(text):
    return tuple(item if "/" in item else "interfaces/" + item for item in text.split())


TABLES = {
    "signature": tables(
        "calls positions parameters docstrings forwarded callbacks opaque exceptions"
    ),
    "choices": tables("choices options dtypes frequencies groupby compression missing"),
    "overloads": tables("overloads literals"),
    "docs": tables(
        "manual inventory class-tables examples guides redirects deprecations"
    ),
    "returns": tables(
        "results conditions returns result-types producers intermediates interchange"
    ),
    "examples": tables("examples/cases trials expressions instances examples guides"),
    "tests": tables("extension-tests test-links examples/cases references"),
    "source": tables(
        "locations assignments singletons implementation/public test-links"
    ),
    "references": tables("references"),
    "protocols": tables("callbacks producers extensions"),
    "loops": tables("kernels/dispatch kernels/loops"),
    "abi": tables("native/capsules native/cython native/extensions"),
    "trials": tables("trials missing dtypes frequencies expressions"),
    "backends": tables("engines trials expressions dtypes release/differences"),
}


def records(root, table, column="", accepted=()):
    with (root / (table + ".csv")).open(encoding="utf-8", newline="") as f:
        stream = csv.reader(f)
        header = next(stream)
        position = header.index(column) if column else None
        for record in stream:
            if position is None or record[position] in accepted:
                yield dict(zip(header, record, strict=True))


class Index:
    def __init__(self, root=ROOT):
        self.root = root
        self.api = {row["symbol"]: row for row in read(root / "api.csv")}
        self.targets = {
            row["contract"]: row for row in read(root / "interfaces/targets.csv")
        }
        self.entries = {**self.api, **self.targets}
        self.by_owner = defaultdict(list)
        for row in self.targets.values():
            self.by_owner[row["owner"]].append(row)
        self.pages = {}
        self.prompts = {}

    def resolve(self, query):
        query = query.strip()
        for candidate in paths(query):
            if candidate in self.entries:
                return self.entries[candidate]
            if candidate.startswith(SAS + "."):
                suffix = candidate[len(SAS) :]
                hits = [
                    self.entries[provider + suffix]
                    for provider in SAS_READERS.values()
                    if provider + suffix in self.entries
                ]
                if len(hits) == 1:
                    return hits[0]
            # A module may expose a documented class under another import path.
            head = candidate.partition("(")[0].partition("[")[0]
            while head.startswith("pandas.") and "." in head:
                prefix = self.api.get(head)
                if prefix and prefix["alias"]:
                    alternate = prefix["alias"] + candidate[len(head) :]
                    if alternate in self.entries:
                        return self.entries[alternate]
                head = head.rpartition(".")[0]
        suffix = "." + query
        hits = [name for name in self.api if name.endswith(suffix)]
        if len(hits) == 1:
            return self.api[hits[0]]
        if hits:
            raise ValueError(
                "Ambiguous name. Qualify it with an owner such as "
                + ", ".join(hits[:6])
            )
        close = difflib.get_close_matches(
            query.removeprefix("pd."),
            [name.removeprefix("pandas.") for name in self.api],
            n=4,
        )
        raise ValueError(
            "Unknown pandas expression "
            + query
            + (". Similar names include " + ", ".join(close) if close else "")
        )

    def done(self, row):
        name = row["page"]
        if name not in self.pages:
            data = (self.root / name).read_text(encoding="utf-8")
            self.pages[name] = states(data)
            self.prompts[name] = {
                line.partition('id="')[2].partition('"')[0]: line
                for line in data.splitlines()
                if line.startswith("- [")
            }
        try:
            return self.pages[name][row["anchor"]]
        except KeyError as err:
            raise ValueError("Missing review at " + path(row)) from err

    def summary(self, row):
        return {
            "name": key(row),
            "kind": row["kind"],
            "scope": row["scope"],
            "checklist": path(row),
            "status": "done" if self.done(row) else "open",
        }

    def question(self, row):
        self.done(row)
        primary = self.api[row["progress"]] if "symbol" in row else row
        raw = self.prompts[row["page"]][row["anchor"]]
        tail = raw.split("</a>", 1)[1]
        label = code(key(primary))
        if tail.startswith("[" + label + "]("):
            tail = tail[len(label) + 3 :].partition(") ")[2]
        elif tail.startswith(label + " "):
            tail = tail[len(label) + 1 :]
        else:
            raise ValueError("Review label mismatch at " + path(row))
        question = re.split(r" \[[^\n]*?\]\(", tail.split(" · ")[0], maxsplit=1)[
            0
        ].strip()
        if row.get("group") == "modes":
            question = question.removesuffix(" " + row["evidence"])
        if row.get("group") == "cython":
            question = question.removesuffix(" " + code(row["value"]))
        return question.removeprefix("(" + primary["scope"] + ") ")

    def deferred(self, row):
        return list(records(self.root, "interfaces/deferred", "contract", {key(row)}))

    def info(self, row):
        data = {**row, **self.summary(row)}
        owner = row.get("symbol") or row["owner"]
        if row.get("group") in {"extensions", "deferred"}:
            owner = row["target"]
            data["provider"] = owner
        e = self.api[owner]
        primary = e["progress"]
        primary_e = self.api[primary]
        data["question"] = self.question(row)
        data["topic"] = row.get("group") or e["topic"]
        if row["source"]:
            data["source_url"] = GITHUB + row["source"]
        if e["tests"]:
            data["test_url"] = GITHUB + e["tests"]
            for match in records(self.root, "interfaces/test-links", "symbol", {owner}):
                data["test_relation"] = match["relation"]
        groups = self.by_owner.get(primary, ())
        if groups:
            data["groups"] = list(dict.fromkeys(t["group"] for t in groups))
        for value in records(self.root, "interfaces/calls", "symbol", {primary}):
            if value["form"] == "runtime" or "signature" not in data:
                data["signature"] = value["signature"]
        if row.get("group") == "deferred":
            details = self.deferred(row)
            providers = [r["provider"] for r in details]
            data["providers"] = providers
            data["binding"] = details[0]["binding"]
            if len(providers) > 1:
                signatures = {}
                for call in records(
                    self.root, "interfaces/calls", "symbol", set(providers)
                ):
                    if call["form"] == "runtime" or call["symbol"] not in signatures:
                        signatures[call["symbol"]] = call["signature"]
                if signatures:
                    data["signature"] = " | ".join(
                        name + sig for name, sig in sorted(signatures.items())
                    )
            return data
        if row.get("group") == "interchange":
            data.pop("signature", None)
            detail = next(
                records(self.root, "interfaces/interchange", "contract", {key(row)})
            )
            data["binding"] = detail["provider"]
            if detail["signature"]:
                data["signature"] = detail["signature"]
            return data
        if row.get("group") == "intermediates":
            data.pop("signature", None)
            details = list(
                records(self.root, "interfaces/intermediates", "contract", {key(row)})
            )
            signatures = sorted({d["signature"] for d in details if d["signature"]})
            if signatures:
                data["signature"] = " | ".join(signatures)
            data["binding"] = ", ".join(sorted({d["declaring_class"] for d in details}))
            data["source_relation"] = details[0]["relation"]
            data["variants"] = sorted({d["variant"] for d in details})
            return data
        if primary_e["kind"] in {"data", "type alias", "attribute"}:
            for record in records(self.root, "interfaces/values", "symbol", {primary}):
                data["declaration"] = record["value"]
        for location in records(self.root, "interfaces/locations", "symbol", {owner}):
            data["binding"] = location["binding"]
            data["source_relation"] = location["relation"]
        return data

    def select(self, args):
        for name, row in self.entries.items():
            scope = row["scope"]
            if args.scope is None:
                if scope not in PUBLIC:
                    continue
                if (
                    not any(
                        (
                            args.kind,
                            args.group,
                            args.parameter,
                            args.search,
                            args.origin,
                        )
                    )
                    and row["kind"] not in CALLABLE
                ):
                    continue
            elif args.scope == "public":
                if scope not in PUBLIC:
                    continue
            elif args.scope != "all" and scope != args.scope:
                continue
            if args.kind and row["kind"] != args.kind:
                continue
            if args.group and row.get("group") != args.group:
                continue
            if args.parameter and row.get("parameter") != args.parameter:
                continue
            if (
                args.origin
                and args.origin.lower()
                not in (row.get("origin") or row.get("evidence", "")).lower()
            ):
                continue
            if args.search and args.search.casefold() not in name.casefold():
                continue
            if args.topic:
                source = self.api[row["owner"]] if "contract" in row else row
                haystack = " ".join(
                    (
                        row["section"],
                        row["page"],
                        source["module"],
                        source["topic"],
                        source["section"],
                        source["page"],
                        name,
                    )
                )
                if args.topic.casefold() not in haystack.casefold():
                    continue
            if args.status and self.done(row) != (args.status == "done"):
                continue
            yield row

    def definitions(self, query, topic, kind, status):
        for row in records(self.root, "implementation/definitions"):
            if query.casefold() not in (row["file"] + " " + row["name"]).casefold():
                continue
            if topic and topic.casefold() not in row["file"].casefold():
                continue
            if kind and kind != row["kind"]:
                continue
            state = "done" if self.done(row) else "open"
            if status and state != status:
                continue
            yield {
                **row,
                "record": "definition",
                "status": state,
                "checklist": path(row),
                "source_url": GITHUB + row["source"],
            }

    def evidence(self, table, row):
        record = table.split("/")[-1]
        if table == "interfaces/examples":
            record = "manual example"
        entry = self.entries.get(row.get("contract") or row.get("symbol", ""))
        data = {"record": record, **row}
        if row.get("source", "").startswith("pandas/"):
            data["source_url"] = GITHUB + row["source"]
        if entry:
            data["status"] = "done" if self.done(entry) else "open"
            data["checklist"] = path(entry)
        return data

    def native(self, mode, query, parameter=None, status=None):
        for table in TABLES[mode]:
            for row in records(self.root, table):
                if query and query.casefold() not in " ".join(row.values()).casefold():
                    continue
                if parameter and parameter not in {
                    row.get("dtype"),
                    row.get("field"),
                    row.get("slot"),
                }:
                    continue
                data = self.evidence(table, row)
                if not status or status == data.get("status"):
                    yield data

    def view(self, entry, mode, parameter=None):
        sym = entry.get("symbol") or entry["owner"]
        e = self.api[sym]
        names = {sym, e["progress"]}
        if sym in {
            EXCHANGE + ".get_columns",
            EXCHANGE + ".get_column_by_name",
        } and mode in {"members", "protocols", "returns"}:
            names.add(EXCHANGE + ".get_column")
        if entry.get("group") == "interchange":
            if mode in {"signature", "source", "returns"}:
                for row in records(
                    self.root, "interfaces/interchange", "contract", {key(entry)}
                ):
                    yield self.evidence("interfaces/interchange", row)
                return
            if mode == "members" and not entry.get("target"):
                base = key(entry)
                if base == COLUMN + ".describe_categorical['categories']":
                    base = COLUMN
                for row in self.by_owner[sym]:
                    if row["group"] == "interchange" and key(row).startswith(
                        (base + "[", base + "().", base + "()[", base + ".")
                    ):
                        yield self.summary(row)
                return
        if entry.get("group") == "deferred":
            if mode == "members" and sym == EXPR:
                nested = [
                    row
                    for row in self.by_owner[EXPR]
                    if row["group"] == "deferred"
                    and key(row).rpartition(".")[0] == key(entry)
                ]
                if nested or entry["target"] not in PRODUCERS:
                    for row in nested:
                        yield self.summary(row)
                    return
            details = self.deferred(entry)
            names = {r["provider"] for r in details}
            if mode in {"source", "signature", "returns"}:
                for record in details:
                    yield self.evidence("interfaces/deferred", record)
            if mode == "source":
                names.update(r["binding"] for r in details)
        if entry.get("group") == "extensions" and mode in {
            "signature",
            "source",
            "tests",
            "examples",
        }:
            provider = entry["target"]
            names = {provider, self.api[provider]["progress"]}
        if mode == "members" and e["kind"] == "module":
            for item in self.api.values():
                if item["symbol"].rpartition(".")[0] == sym:
                    yield self.summary(item)
            return
        if mode in {"members", "protocols"}:
            receiver = (
                EXPR
                if key(entry) == QCUT
                else entry.get("target") or PRODUCERS.get(sym, sym)
            )
            if entry.get("group") == "deferred" and sym == EXPR:
                receiver = PRODUCERS.get(entry["target"], entry["target"])
                owners = {receiver}
            elif key(entry) == FLOAT_FORMAT:
                owners = {"pandas.set_eng_float_format"}
            elif entry.get("target") and (
                receiver == TABLE_ITERATOR or entry["group"] == "interchange"
            ):
                owners = {receiver}
            else:
                owners = {sym, receiver}
                if sym in {EXCHANGE + ".get_columns", EXCHANGE + ".get_column_by_name"}:
                    owners.add(EXCHANGE + ".get_column")
            if receiver == SAS:
                owners.update(SAS_READERS.values())
            if e["alias"] and not any(v["owner"] == sym for v in self.api.values()):
                owners.add(e["alias"])
            for row in self.api.values():
                if row["owner"] in owners and (
                    mode == "members" or row["scope"] == "protocol"
                ):
                    data = self.summary(row)
                    data["base_class"] = row["base_class"]
                    yield data
            if mode == "members":
                for name in sorted(owners):
                    for row in self.by_owner.get(name, ()):
                        if (
                            (
                                row["group"] == "deferred"
                                and key(row).rpartition(".")[0] == name
                            )
                            or row["kind"] == "mapping field"
                            or row["group"]
                            in {
                                "intermediates",
                                "interchange",
                                "plotting",
                                "extensions",
                            }
                        ):
                            yield self.summary(row)
                return
        if mode in {"contracts", "protocols"}:
            for name in sorted(names):
                for row in self.by_owner.get(name, ()):
                    if parameter and row["parameter"] != parameter:
                        continue
                    if mode == "protocols" and row["group"] not in {
                        "indexing",
                        "callbacks",
                        "extensions",
                        "interchange",
                    }:
                        continue
                    yield {
                        **self.summary(row),
                        "parameter": row["parameter"],
                        "group": row["group"],
                        "evidence": row["evidence"],
                    }
            if mode == "contracts":
                return
        if mode == "abi":
            if sym == "pandas":
                yield from self.native(mode, "", parameter)
            else:
                source = e["source"].partition("#")[0]
                if source.startswith("pandas/_libs/"):
                    prefix = source.partition(".")[0].replace("/", ".")
                elif sym.startswith(
                    (
                        "pandas.read_csv",
                        "pandas.read_table",
                        "pandas.read_fwf",
                        "pandas.io.parsers.",
                    )
                ):
                    prefix = "_pandas_parser_CAPI"
                elif any(
                    s in sym
                    for s in ("datetime", "Timestamp", "Timedelta", "Period", "to_json")
                ):
                    prefix = "_pandas_datetime_CAPI"
                else:
                    return
                yield from self.native(mode, prefix, parameter)
            return
        kernels = set()
        if mode == "loops":
            if sym in PRODUCERS and sym.endswith(
                (".groupby", ".rolling", ".expanding", ".ewm")
            ):
                prefix = PRODUCERS[sym] + "."
                names.update(n for n in self.api if n.startswith(prefix))
            if entry.get("target"):
                names.add(entry["target"])
        if entry.get("group") == "intermediates" and mode in {
            "returns",
            "signature",
            "source",
        }:
            for row in records(
                self.root, "interfaces/intermediates", "contract", {key(entry)}
            ):
                yield self.evidence("interfaces/intermediates", row)
            return
        if entry.get("group") == "expressions" and mode in {
            "trials",
            "examples",
            "backends",
        }:
            for row in records(
                self.root, "interfaces/expressions", "contract", {key(entry)}
            ):
                yield self.evidence("interfaces/expressions", row)
            return
        for table in TABLES[mode]:
            if table == "interfaces/compression":
                if sym not in {"pandas.read_csv", "pandas.read_table"}:
                    continue
                rows = records(self.root, table)
            elif table == "kernels/loops":
                if not kernels:
                    continue
                rows = records(self.root, table, "kernel", kernels)
            elif table == "interfaces/options":
                if sym not in {
                    "pandas.get_option",
                    "pandas.set_option",
                    "pandas.options",
                    "pandas.reset_option",
                    "pandas.option_context",
                    "pandas.describe_option",
                }:
                    continue
                rows = records(self.root, table)
            elif (
                table == "interfaces/dtypes" and sym == "pandas.api.types.pandas_dtype"
            ):
                rows = records(self.root, table)
            elif table == "interfaces/groupby":
                rows = records(self.root, table, "owner", names)
            else:
                rows = records(self.root, table, "symbol", names)
            for row in rows:
                if parameter and parameter not in {
                    row.get("parameter"),
                    row.get("key"),
                    row.get("dtype"),
                }:
                    continue
                if (
                    table == "interfaces/references"
                    and mode == "tests"
                    and row["category"] != "test"
                ):
                    continue
                if table == "kernels/dispatch":
                    kernels.add(row["kernel"])
                yield self.evidence(table, row)
