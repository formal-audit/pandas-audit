"""Build reference, module, object and behavioral checklists with shared progress."""

from __future__ import annotations

from collections import defaultdict
from pathlib import PurePosixPath

from .model import API_FIELDS, GITHUB, SCOPES
from .pages import (
    Page,
    assign,
    code,
    item_link,
    link,
    member_section,
    module_section,
    nav,
    order,
)

CHAPTERS = {
    "io": "Round trip independent fixtures. Compare inferred and requested schema, index metadata, nulls, stream position, engine selection and resource ownership.",
    "general_functions": "Write out the expected key pairs, bin memberships or scalar conversions. Inspect labels and dtype as well as values.",
    "series": "Use an index whose labels differ from positions. Vary duplicate labels, missing values, storage and views of the original data.",
    "frame": "Use a nonsquare frame with mixed dtypes and reordered labels. Check alignment on each axis and whether a write changes the intended object.",
    "arrays": "Check scalar and array behavior together. Compare logical values with the physical representation, mask, unit and storage type.",
    "indexing": "Work out each match as a sequence of positions. Compare duplicates, absent keys, slices and level names with the returned indexer.",
    "offset_frequency": "Compare calendar rules with elapsed time. Include off-rule starts, short months, observed holidays and timezone transitions.",
    "window": "List the observations in each window before applying the reduction. Check weights, missing values, boundary inclusion and minimum counts.",
    "groupby": "Partition rows by exact keys and reconstruct their original positions. Compare reduction and transformation paths, including empty groups and missing keys.",
    "resampling": "Assign timestamps to intervals before computing aggregates. Check origin, offset, labels, empty bins and timezone transitions.",
    "style": "Use reproducible identifiers and inspect the rendered table alongside the underlying data. Vary subsets, escaping, templates and output formats.",
    "plotting": "Use a noninteractive backend and inspect axes, coordinates, labels and converter state.",
    "options": "Check the registered default, validation and restoration, including nested contexts and exceptional exits.",
    "extensions": "Test through the public caller and through a minimal third-party extension. Check required methods, fallbacks and ownership.",
    "testing": "Perturb one part of the expected result at a time. Check diagnostics and the precise conditions for warnings and exceptions.",
    "missing_value": "Compare scalar behavior with missing-value masks in arrays, reductions, joins and boolean indexing.",
    "aliases": "Compare the type alternatives with runtime acceptance and the documented signatures that use them.",
}

GROUPS = {
    "missing": (
        "CSV missing tokens",
        "Missing tokens",
        "The trials use a quoted token in a column that also contains ordinary text. Vary the context before generalizing.",
    ),
    "options": (
        "Registered options",
        "Options",
        "Compare attribute and option-function access. Use an isolated context for changes.",
    ),
    "environment": (
        "Process, build and plugin settings",
        "Settings",
        "Use a fresh process for import-time settings. Record the effective configuration.",
    ),
    "frequencies": (
        "Frequency spellings",
        "Frequencies",
        "Each spelling is tried as an offset and as a period rule. Inspect the parser outcomes and warning categories.",
    ),
    "dtypes": (
        "Extension dtype spellings",
        "Dtypes",
        "Compare registered dtype construction with the storage and missing scalar of an actual array.",
    ),
    "groupby": (
        "GroupBy string operations",
        "Named operations",
        "A registered operation can have restrictions on dtype, shape or caller. Check the corresponding method and its string dispatch separately.",
    ),
    "compression": (
        "File suffixes and compression",
        "Suffixes",
        "Check inference from file names separately from the explicit compression option.",
    ),
    "expressions": (
        "Expression syntax and name resolution",
        "Expressions",
        "Use the [fixed inputs](../examples/expressions.py) to compare parser and engine combinations. The [trial table](expressions.csv) records the result type or rejection for each combination. Check the operand dtype and resolver order before generalizing.",
    ),
    "intermediates": (
        "Members of intermediate results",
        "Result members",
        "Start with the producing operation and inspect the [input variants and providers](intermediates.csv). An observed name can be specific to a storage format or an inherited method that rejects the call. The configuration and availability form part of each check.",
    ),
    "interchange": (
        "DataFrame interchange",
        "Column protocol",
        "Follow [`DataFrame.__dataframe__`](../reference/frame.md#dataframe-dataframe) through a column to its buffers. Compare the column dtype with the physical data, validity and offset dtypes. A validity or offsets buffer may be absent. Check the [text and categorical example](../examples/README.md) and capture the warning on the protocol entry point.",
    ),
    "plotting": (
        "Plot settings and grouped plots",
        "Plotting",
        "Inspect each plotting backend with distinct group labels and verify that the temporary settings are restored.",
    ),
    "deferred": (
        "Deferred column expressions",
        "Deferred members",
        "Build an expression with [`pandas.col`](../reference/general_functions.md#col) and evaluate it with [`select`](../reference/frame.md#dataframe-select), [`assign`](../reference/frame.md#dataframe-assign), [`filter`](../reference/frame.md#dataframe-filter) or [`loc`](indexing.md#dataframe-loc-key). [`Expression.__getattr__`](../objects/api.typing/Expression.md#api-typing-expression-getattr) defers attribute access until evaluation. A unique column label selects a Series. A repeated label can select a DataFrame. Follow the provider links to check the receiver and dtype. [`case_when`](../objects/api.typing/Expression.md#api-typing-expression-case-when) has its own expression method.",
    ),
    "extensions": (
        "Extension contracts",
        "Extension hooks",
        "Exercise optional hooks through concrete types. Each source link points to an example implementation when the base class omits the hook.",
    ),
    "indexing": (
        "Selection and assignment",
        "Indexing",
        "Use the same logical data with distinct labels and positions. Include chained access, missing values and shared buffers.",
    ),
    "modes": (
        "Parameter choices",
        "Choices",
        "Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.",
    ),
    "callbacks": (
        "Callable parameters",
        "Callbacks",
        "Test a deterministic callable with recorded inputs, then a callable that raises. Declarations can describe a container of callables.",
    ),
    "results": (
        "Result fields and conditions",
        "Results",
        "Check the return type before indexing it. Use the indicated options to obtain tuple fields and check yielded values separately from a final return.",
    ),
    "capsules": (
        "Parser and datetime C capsules",
        "C capsules",
        "These are private integration points. Check slot order and declaration against the release header, assignment and implementation.",
    ),
    "cython": (
        "Cython capsule exports",
        "Cython exports",
        "These private entries come from the installed extension modules. The CSV distinguishes direct definitions, containing modules and generated utility code.",
    ),
    "loops": (
        "Cython fused specializations",
        "Loops",
        "A compiled signature is a possible implementation. Confirm that the public caller reaches it for the selected input.",
    ),
    "dispatch": (
        "Group, window and join kernels",
        "Kernels",
        "The dispatch table links registries and method bodies to possible compiled implementations. Check dtype conversion, conditional branches and fallback behavior.",
    ),
}

EVIDENCE = {
    "modes": "interfaces/choices.csv",
    "indexing": "interfaces/members.csv",
    "dispatch": "kernels/dispatch.csv",
    "capsules": "native/capsules.csv",
    "cython": "native/cython.csv",
    "loops": "kernels/loops.csv",
}


def links(c):
    related = defaultdict(dict)
    for t in c.targets.values():
        if t.scope == "internal":
            continue
        related[t.owner].setdefault(t.group, t)
    return related


def row(c, e, path, objects, related, seen):
    name = code(e.symbol)
    if e.page != path or e.symbol in seen or e.progress != e.symbol:
        detail = (
            " · " + item_link(path, c[e.progress], "Shared review")
            if e.progress != e.symbol
            else ""
        )
        return "- " + item_link(path, e) + detail
    seen.add(e.symbol)
    dest = e.reference or GITHUB + e.source
    extra = []
    if e.symbol in objects:
        extra.append(link(path, "Members", objects[e.symbol]))
    if e.alias:
        extra.append(item_link(path, c[e.alias], "Alias target"))
    for group, t in related.get(e.symbol, {}).items():
        extra.append(link(path, GROUPS[group][1], t.page, t.anchor))
    if e.source and e.reference:
        extra.append(f"[Source]({GITHUB + e.source})")
    if e.tests:
        extra.append(f"[Test lead]({GITHUB + e.tests})")
    label = f"[{name}]({dest})"
    text = e.question
    if e.scope in SCOPES[3:]:
        label += f" ({e.scope})"
    return (
        f'- [ ] <a id="{e.anchor}"></a>{label} {text} ' + " · ".join(extra)
        if extra
        else f'- [ ] <a id="{e.anchor}"></a>{label} {text}'
    )


def reference_pages(c, render):
    for chapter, sections in c.chapters.items():
        path = f"reference/{chapter}.md"
        name = " / ".join(title for title, url in sections)
        top = nav(
            path,
            *(
                link(path, "Reference" if len(sections) == 1 else title, url)
                for title, url in sections
            ),
            link(path, "Interfaces", "interfaces/README.md"),
        )
        page = Page(path, name, top, CHAPTERS[chapter])
        for symbol, section_chapter, topic, section, ref, first in c.placements:
            if section_chapter == chapter:
                if len(sections) > 1 and section != topic:
                    section = topic + " / " + section
                page.add(section, render(c[symbol], path))
        page.finish(c)


def module_pages(c, render):
    index = "modules/README.md"
    intro = "Each module groups its visible names by scope. The [namespace table](../interfaces/namespaces.csv) records directory, export and lazy lookup evidence. The [module policy](../interfaces/modules.csv) identifies the namespaces searched."
    overview = Page(
        index,
        "Module map",
        nav(index, link(index, "Objects", "objects/README.md")),
        intro,
    )
    for module in c.modules:
        path = f"modules/{module}.md"
        title = code(module)
        section = ".".join(module.split(".")[:2])
        overview.add(section, "- " + link(index, title, path))
        page = Page(
            path,
            title,
            nav(
                path,
                link(path, "Module map", index),
                link(path, "Objects", "objects/README.md"),
            ),
            "Follow a linked name for its review. Import visibility alone does not establish a public guarantee.",
        )
        page.add("Access", render(c[module], path))
        for e in sorted(c.entries.values(), key=lambda v: v.symbol):
            if e.owner or e.symbol == module:
                continue
            if (
                e.module == module
                or e.symbol in c.modules
                and e.symbol.rpartition(".")[0] == module
            ):
                page.add(
                    module_section(e) if e.symbol not in c.modules else "Submodules",
                    render(e, path),
                )
        page.finish(c)
    overview.finish(c)


def object_pages(c, render, objects):
    by_owner = defaultdict(list)
    for e in c.entries.values():
        if e.owner:
            by_owner[e.owner].append(e)
    idx = "objects/README.md"
    listing = Page(
        idx,
        "Objects and accessors",
        nav(idx, link(idx, "Module map", "modules/README.md")),
        "Use the class or accessor page to review inherited members, special methods and extension hooks. See [constructed instances](../interfaces/instances.csv) and [member resolution](../interfaces/members.csv) for the discovery evidence.",
    )
    for owner, path in sorted(objects.items()):
        e = c[owner]
        group = e.module if e.public else e.scope.capitalize()
        listing.add(
            group,
            "- " + link(idx, code(owner), path) + " · " + item_link(idx, e, "Owner"),
        )
        page = Page(
            path,
            code(owner),
            nav(path, item_link(path, e, "Owner"), link(path, "Object index", idx)),
            e.question,
        )
        for member in sorted(
            by_owner[owner], key=lambda v: (v.leaf.startswith("_"), v.leaf)
        ):
            page.add(member_section(member), render(member, path))
        page.finish(c)
    listing.finish(c)


def target_pages(c):
    pages = {}
    mode_index = "interfaces/modes/README.md"
    modes = Page(
        mode_index,
        "Parameter choices",
        nav(mode_index, link(mode_index, "Interfaces", "interfaces/README.md")),
        "Use the [choice table](../choices.csv) to distinguish evidence from annotations, the manual, boolean defaults and registries. The [comparison sites](../comparisons.csv) include internal and rejected values.",
    )
    for t in sorted(
        c.targets.values(), key=lambda t: (t.page, t.section, t.owner, t.parameter)
    ):
        path = t.page
        if path not in pages:
            title, _, description = GROUPS[t.group]
            parent = "interfaces/README.md"
            if t.group == "modes":
                parent = mode_index
                chapter = PurePosixPath(path).stem
                if chapter in c.chapters:
                    name = " / ".join(label for label, url in c.chapters[chapter])
                    section = "Reference"
                elif chapter.startswith("members."):
                    name = "Other members in " + chapter.removeprefix("members.")
                    section = "Objects"
                else:
                    name = chapter.capitalize()
                    section = "Other visible paths"
                title += " for " + name
                modes.add(section, "- " + link(mode_index, name, path))
            elif t.group in {"capsules", "cython", "dispatch", "loops"}:
                parent = path.split("/")[0] + "/README.md"
            evidence = EVIDENCE.get(t.group, "interfaces/" + t.group + ".csv")
            pages[path] = Page(
                path,
                title,
                nav(
                    path, link(path, "Index", parent), link(path, "Evidence", evidence)
                ),
                description,
            )
        text = code(t.contract)
        if t.reference and t.section != t.owner:
            text = link(path, text, t.reference)
        extra = []
        if t.target:
            extra.append(item_link(path, c[t.target], code(t.target)))
        if t.group == "deferred":
            for provider in c.info["deferred_alternatives"].get(t.contract, ()):
                extra.append(item_link(path, c[provider], code(provider)))
        if t.group == "modes":
            extra.append(t.evidence)
        if t.contract in c.info.get("trials", ()):
            extra.append(link(path, "Trials", "interfaces/trials.csv"))
        if t.source and (
            t.source != c[t.owner].source
            or t.group in {"dispatch", "loops", "capsules", "cython"}
        ):
            extra.append(f"[Source]({GITHUB + t.source})")
        if t.group == "cython":
            extra.insert(0, code(t.value))
        if t.group in {"environment", "intermediates"}:
            extra.append(item_link(path, c[t.owner], "Owner"))
        suffix = (" " + " · ".join(extra)) if extra else ""
        pages[path].add(
            t.section, f'- [ ] <a id="{t.anchor}"></a>{text} {t.question}{suffix}'
        )
    for path, page in pages.items():
        page.finish(
            c,
            lambda name, path=path: (
                item_link(path, c[name]) if name in c.entries else name
            ),
            toc=len(page.sections) < 70,
        )
    modes.finish(c)


def collect(c):
    objects = assign(c)
    related = links(c)
    seen = set()

    def render(e, path):
        return row(c, e, path, objects, related, seen)

    reference_pages(c, render)
    module_pages(c, render)
    object_pages(c, render, objects)
    expected = {e.progress for e in c.entries.values()}
    if seen != expected:
        raise ValueError(("Unplaced review", sorted(seen ^ expected)[:5]))
    target_pages(c)
    c.csv("api.csv", API_FIELDS, (e.record() for e in order(c)), ordered=True)
    fields = "contract owner kind group section parameter value target source reference scope page anchor evidence"
    c.csv(
        "interfaces/targets.csv",
        fields,
        (
            tuple(getattr(t, f) for f in fields.split())
            for t in sorted(
                c.targets.values(),
                key=lambda t: (t.page, t.section, t.owner, t.parameter),
            )
        ),
        ordered=True,
    )
