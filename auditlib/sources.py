"""Create per-directory definition lists and link them to public spellings."""

from __future__ import annotations

from collections import defaultdict
from pathlib import PurePosixPath

from .model import GITHUB
from .pages import Anchors, Page, code, item_link, link, nav


def bucket(file):
    path = PurePosixPath(file)
    group = ".".join(path.parts[:-1])
    if group in {
        "pandas._libs",
        "pandas._libs.tslibs",
        "pandas.core",
    } and path.suffix in {".pyi", ".pxd"}:
        return group + ".declarations"
    if group == "pandas._libs" and file.endswith(".pxi.in"):
        return group + ".templates"
    return group


def collect(c):
    anchors = Anchors()
    grouped = defaultdict(list)
    for file in c.definitions:
        grouped[bucket(file)].append(file)

    linked = defaultdict(list)
    for e in c.entries.values():
        if e.source:
            linked[e.source].append(e)
    pages = {}
    rows = []
    files = []
    index = "implementation/README.md"
    listing = Page(
        index,
        "Release source definitions",
        nav(
            index,
            link(index, "Modules", "modules/README.md"),
            link(index, "Native interfaces", "native/README.md"),
        ),
        "[Definitions](definitions.csv) · [Name locations](public.csv) · [File index](pages.csv) · [Source hashes](files.csv)",
        "Check a definition once for its local behavior. Check each calling contract separately for conversion, alignment and dispatch. A source position can point to a binding or a containing class. The [location table](../interfaces/locations.csv) records the relationship.",
        "Python includes methods, local functions and lambdas. Cython entries point to declaration lines, including template origins. C and C++ entries include function definitions and function-like macros. The [release guide](../release/README.md) describes the boundaries.",
    )
    for group, groupfiles in sorted(grouped.items()):
        path = f"implementation/{group}.md"
        block = ".".join(group.split(".")[:2])
        listing.add(block, "- " + link(index, code(group), path))
        doc = Page(
            path,
            code(group),
            nav(
                path,
                link(path, "Source index", index),
                link(path, "Locations", "interfaces/locations.csv"),
            ),
            "Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.",
        )
        for file in sorted(groupfiles):
            file_anchor = anchors.get(path, "file-" + file)
            pages[file] = (path, file_anchor)
            files.append((file, path, file_anchor))
            doc.add(file, f'<a id="{file_anchor}"></a>[Source file]({GITHUB + file})\n')
            for body in c.definitions[file]:
                name = body.name
                src = file + f"#L{body.first}"
                anchor = anchors.get(
                    path, f"{PurePosixPath(file).name}-{name}-L{body.first}"
                )
                pages.setdefault(src, (path, anchor))
                rows.append(
                    (name, body.kind, file, body.first, body.last, src, path, anchor)
                )
                targets = sorted(
                    (e for e in linked[src] if e.symbol == e.progress and e.public),
                    key=lambda e: (
                        e.symbol.rsplit(".", 1)[-1] != name.split(".")[-1],
                        not bool(e.role),
                        len(e.symbol),
                        e.symbol,
                    ),
                )
                extra = []
                if targets:
                    extra.append(item_link(path, targets[0]))
                    if len(targets) > 1:
                        extra.append(
                            link(path, "Other names", "implementation/public.csv")
                        )
                suffix = " · " + " · ".join(extra) if extra else ""
                doc.add(
                    file,
                    f'- [ ] <a id="{anchor}"></a>[{code(name)}]({GITHUB + src}) ({body.kind}){suffix}',
                )
        doc.finish(c, titles=code)
    listing.finish(c)
    c.csv(
        "implementation/definitions.csv",
        "name kind file first last source page anchor",
        rows,
        ordered=True,
    )
    c.csv("implementation/pages.csv", "file page anchor", files)
    public = []
    for e in c.entries.values():
        if e.source:
            relation, provider = c.info["locations"][e.symbol]
            path, anchor = pages.get(e.source, pages[e.source.partition("#")[0]])
            public.append(
                (
                    e.symbol,
                    e.source,
                    relation,
                    provider,
                    "definition" if e.source in pages else "file",
                    path,
                    anchor,
                )
            )
    c.csv(
        "implementation/public.csv",
        "symbol source relation provider match page anchor",
        public,
    )
