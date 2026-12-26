"""Shared markup and ordering for the review pages."""

from __future__ import annotations

import posixpath
import re
from collections import defaultdict
from pathlib import PurePosixPath


def slug(text):
    return (
        re.sub("[^a-z0-9]+", "-", text.removeprefix("pandas.").lower()).strip("-")
        or "item"
    )


class Anchors:
    def __init__(self):
        self.used = defaultdict(set)

    def get(self, page, text):
        base = key = slug(text)
        i = 1
        while key in self.used[page]:
            i += 1
            key = base + "-" + str(i)
        self.used[page].add(key)
        return key


def code(name):
    if "`" in name:
        return "`` " + name + " ``"
    return "`" + name + "`"


def link(page, label, path, anchor=""):
    if "://" in path:
        href = path
    elif path == page and anchor:
        href = ""
    else:
        href = posixpath.relpath(path, posixpath.dirname(page) or ".")
    if anchor:
        href += "#" + anchor
    return f"[{label}]({href})"


def item_link(page, e, label=""):
    return link(page, label or code(e.symbol), e.page, e.anchor)


def nav(page, *items):
    return " · ".join(
        [
            link(page, "All topics", "README.md"),
            *items,
            link(page, "Audit guide", "guide.md"),
        ]
    )


class Page:
    def __init__(self, path, title, *paragraphs):
        self.path = path
        self.blocks = ["# " + title, *filter(None, paragraphs)]
        self.sections = {}

    def add(self, group, line):
        self.sections.setdefault(group, []).append(line)

    def finish(self, c, titles=None, toc=True):
        anchors = Anchors()
        tags = {
            name: anchors.get(self.path, "section-" + name) for name in self.sections
        }
        if toc and len(tags) > 1:
            self.blocks.append(
                " · ".join(
                    f"[{key.removeprefix('pandas.')}](#{anchor})"
                    for key, anchor in tags.items()
                )
            )
        for name, lines in self.sections.items():
            title = titles(name) if titles else name
            self.blocks.extend(
                [f'<a id="{tags[name]}"></a>', "## " + title, "\n".join(lines)]
            )
        c.put(self.path, "\n\n".join(self.blocks))


def member_section(e):
    if e.availability == "unresolved":
        return "Unresolved spellings"
    if e.scope == "protocol" or e.leaf.startswith("_"):
        return "Protocols and hooks"
    if e.role or "table" in e.origins:
        return "Manual entries"
    if e.kind == "method":
        return "Methods"
    if e.kind == "accessor":
        return "Accessors"
    return "Properties and attributes"


def module_section(e):
    if e.symbol == e.module:
        return "Access"
    if e.scope == "exposed":
        return "Other visible names"
    if e.scope == "compatibility":
        return "Compatibility"
    return {
        "function": "Functions",
        "class": "Classes",
        "exception": "Warnings and errors",
        "module": "Submodules",
        "type alias": "Type aliases",
    }.get(e.kind, "Data and attributes")


def order(c):
    """Preserve reference order before module and object supplements."""
    names = dict.fromkeys(row[0] for row in c.placements)
    for e in sorted(
        c.entries.values(),
        key=lambda e: (
            bool(e.owner),
            e.module,
            e.owner,
            e.symbol != e.module,
            e.symbol,
        ),
    ):
        names.setdefault(e.symbol, None)
    return [c[symbol] for symbol in names]


def object_page(c, owner):
    e = c[owner]
    folder = e.module.removeprefix("pandas.")
    name = owner.removeprefix(e.module + ".")
    if e.scope == "compatibility":
        name = "compat-" + name
    return f"objects/{folder}/{name}.md"


def assign(c):
    anchors = Anchors()
    pages = {}
    for e in order(c):
        if e.owner:
            pages.setdefault(e.owner, object_page(c, e.owner))
        if not e.page:
            if e.owner:
                e.page = pages[e.owner]
                e.topic = e.owner
                e.section = member_section(e)
            else:
                e.page = f"modules/{e.module}.md"
                e.topic = e.module
                e.section = module_section(e)
        if e.symbol == e.progress:
            e.anchor = anchors.get(e.page, e.symbol)
    for e in c.entries.values():
        if e.symbol != e.progress:
            e.page, e.anchor = c[e.progress].page, c[e.progress].anchor

    for t in c.targets.values():
        e = c[t.owner]
        if t.group == "modes":
            chapter = choice_page(c, e)
            t.page = f"interfaces/modes/{chapter}.md"
        elif t.group in {"loops", "dispatch"}:
            t.page = f"kernels/{t.group}.md"
        elif t.group in {"capsules", "cython"}:
            t.page = f"native/{t.group}.md"
        else:
            t.page = f"interfaces/{t.group}.md"
        t.anchor = anchors.get(t.page, t.contract)
    return pages


def choice_page(c, e):
    if e.page.startswith("reference/"):
        return PurePosixPath(e.page).stem
    if not e.public:
        return e.scope
    if e.owner and c[e.owner].page.startswith("reference/"):
        return "members." + PurePosixPath(c[e.owner].page).stem
    if "GroupBy" in e.owner:
        return "members.groupby"
    if "Resampler" in e.owner:
        return "members.resampling"
    if e.owner.startswith("pandas.api.typing."):
        return "members.typing"
    return "members." + e.module.removeprefix("pandas.")
