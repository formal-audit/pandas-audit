"""The review mark is editable independently of generated evidence."""

from __future__ import annotations

import hashlib
import re
from pathlib import PurePosixPath

from .model import read, table

MANIFEST = "release/index.csv"
SUPPORT = (
    "release/artifacts.csv",
    "release/wheel-files.csv",
    "release/profiles.csv",
    "release/baseline.csv",
    "release/differences.csv",
    "requirements.txt",
)
MARK = re.compile(r'^- \[[xX]\](?= <a id=")', re.MULTILINE)


def normalize(name, text):
    text = text.replace("\r\n", "\n")
    return MARK.sub("- [ ]", text) if name.endswith(".md") else text


def digest(name, text):
    return hashlib.sha256(normalize(name, text).encode("utf-8")).hexdigest()


def generate(c, root):
    rows = [(name, "map", digest(name, data)) for name, data in c.files.items()]
    for name in SUPPORT:
        rows.append(
            (name, "input", digest(name, (root / name).read_text(encoding="utf-8")))
        )
    return table("file role sha256", sorted(rows))


def verify(root):
    seen = set()
    for item in read(root / MANIFEST):
        name = item["file"]
        path = PurePosixPath(name)
        if path.is_absolute() or ".." in path.parts or name in seen:
            raise ValueError("Invalid manifest path " + name)
        seen.add(name)
        if digest(name, (root / name).read_text(encoding="utf-8")) != item["sha256"]:
            raise ValueError("Evidence differs from the release manifest in " + name)
    if not set(SUPPORT).issubset(seen):
        raise ValueError("Missing release input")
    return seen
