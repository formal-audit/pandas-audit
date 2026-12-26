"""Records shared by the release readers and Markdown renderer."""

from __future__ import annotations

import csv
import hashlib
import io
import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

VERSION = "3.1.2"
NUMPY = "2.5.5"
TAG = "c00460c6f8607524c07f0b506fb232256e1dded2"
GITHUB = f"https://github.com/pandas-dev/pandas/blob/v{VERSION}/"
DOCS = "https://pandas.pydata.org/pandas-docs/version/3.1/"
API = DOCS + "reference/index.html"
ROOT = Path(__file__).resolve().parents[1]
UNKNOWN = object()
API_FIELDS = "symbol kind origin role topic section page reference source tests alias base_class scope module owner anchor availability progress"
PUBLIC_SCOPES = ("public", "documented", "protocol", "exported", "observed")
SCOPES = (*PUBLIC_SCOPES, "compatibility", "exposed", "internal")


def clean(s):
    """Keep machine fields on a single line without absolute paths or object addresses."""
    s = re.sub(r" at 0x[0-9A-Fa-f]{6,}\b", "", str(s))
    return " ".join(s.replace("\u200b", "").split())


def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def table(fields, rows):
    data = io.StringIO(newline="")
    writer = csv.writer(data, lineterminator="\n")
    fields = fields.split() if isinstance(fields, str) else fields
    writer.writerow(fields)
    for row in rows:
        if len(row) != len(fields):
            raise ValueError((fields, row))
        writer.writerow(row)
    return data.getvalue()


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


@dataclass
class Entry:
    symbol: str
    module: str = ""
    kind: str = ""
    scope: str = ""
    origins: set[str] = field(default_factory=set)
    role: str = ""
    reference: str = ""
    source: str = ""
    tests: str = ""
    alias: str = ""
    base_class: str = ""
    owner: str = ""
    topic: str = ""
    section: str = ""
    page: str = ""
    anchor: str = ""
    obj: object = field(default=UNKNOWN, repr=False)
    parent: object = field(default=UNKNOWN, repr=False)
    binding: str = ""
    availability: str = ""
    progress: str = ""
    manual_source: str = ""
    question: str = ""

    @property
    def origin(self):
        return " ".join(sorted(self.origins))

    @property
    def leaf(self):
        return self.symbol.rpartition(".")[2]

    @property
    def public(self):
        return self.scope in PUBLIC_SCOPES

    def record(self):
        return tuple(getattr(self, key) for key in API_FIELDS.split())


@dataclass
class Target:
    contract: str
    owner: str
    kind: str
    group: str
    section: str
    parameter: str = ""
    value: str = ""
    target: str = ""
    source: str = ""
    reference: str = ""
    scope: str = "public"
    page: str = ""
    anchor: str = ""
    question: str = ""
    evidence: str = ""


class Catalog:
    """Keep public spellings, review locations and evidence in separate tables."""

    def __init__(self, src):
        self.src = Path(src)
        self.entries = {}
        self.targets = {}
        self.modules = {}
        self.chapters = {}
        self.placements = []
        self.routes = {}
        self.files = {}
        self.definitions = {}
        self.info = {}
        self.alerts = defaultdict(list)

    def target(self, name, owner, kind, group, section, question, **kwargs):
        e = self[owner]
        kwargs.setdefault("reference", e.reference)
        kwargs.setdefault("source", e.source)
        kwargs.setdefault("scope", e.scope)
        if name in self.targets or name in self.entries:
            raise ValueError("Duplicate contract " + name)
        target = Target(name, owner, kind, group, section, question=question, **kwargs)
        self.targets[name] = target
        return target

    def __getitem__(self, key):
        return self.entries[key]

    def add(self, name, origin, *, scope="", **meta):
        if name not in self.entries:
            self.entries[name] = Entry(name)
        e = self.entries[name]
        e.origins.update(origin.split())
        if scope and (not e.scope or SCOPES.index(scope) < SCOPES.index(e.scope)):
            e.scope = scope
        for k, v in meta.items():
            if k in ("obj", "parent"):
                if getattr(e, k) is UNKNOWN:
                    setattr(e, k, v)
            elif v and not getattr(e, k):
                setattr(e, k, v)
        return e

    def module_for(self, name):
        while name and name not in self.modules:
            name = name.rpartition(".")[0]
        return name

    def put(self, path, content):
        if path in self.files:
            raise ValueError("Duplicate output " + path)
        self.files[path] = content.rstrip("\n") + "\n"

    def csv(self, path, fields, rows, ordered=False):
        if not ordered:
            rows = sorted(set(rows))
        self.put(path, table(fields, rows))

    def alert(self, label, issue):
        self.alerts[label].append(issue)
