"""Generate the coverage tables from the discovery evidence and review locations."""

from __future__ import annotations

import csv
import io
from collections import defaultdict

from .model import PUBLIC_SCOPES
from .pages import code, link

PAGE = "interfaces/coverage.md"


def report(load):
    def rows(name):
        return csv.DictReader(io.StringIO(load(name + ".csv"), newline=""))

    def table(name):
        return rows("interfaces/" + name)

    api = {r["symbol"]: r for r in rows("api")}
    contracts = {r["contract"]: r for r in table("targets")}
    mapping = {**api, **contracts}
    public = {n for n, r in mapping.items() if r["scope"] in PUBLIC_SCOPES}

    def checked(keys):
        absent = keys - mapping.keys()
        if absent:
            raise ValueError("Missing destination for " + min(absent))
        return {mapping[name]["page"] + "#" + mapping[name]["anchor"] for name in keys}

    lines = [
        "# Public interface coverage",
        "",
        "[All topics](../README.md) · [Interface index](README.md) · [Scope rules](../release/README.md#public-coverage) · [Reproduce](../release/README.md#reproduce)",
        "",
        "Use these tables to trace a name from its discovery source to a review. The columns come from the release evidence and the Markdown locations in [api.csv](../api.csv) and [targets.csv](targets.csv). A destination means that a review is available. Its checkbox records the decision.",
        "",
        "[Discovery sources](#sources) · [Reference topics](#reference) · [Namespaces](#namespaces) · [Classes and accessors](#objects)",
        "",
        '<a id="sources"></a>',
        "",
        "## Discovery sources",
        "",
        "Each row uses distinct spellings within that source. Indexed names include related nonpublic paths. Public means the path is included by `--public`. Reviews are distinct checkbox locations across the indexed names. Repeated manual placements and re-exports can share locations.",
        "",
        "| Evidence | Discovered | Indexed | Public | Reviews |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for label, name, key in (
        ("Sphinx Python objects", "interfaces/inventory", "target"),
        ("Reference tables", "interfaces/manual", "symbol"),
        ("Class tables", "interfaces/class-tables", "symbol"),
        ("API test expectations", "release/api-tests", "symbol"),
        ("Explicit exports", "interfaces/exports", "symbol"),
        ("Class directories and bases", "interfaces/class-scan", "symbol"),
        ("Concrete fields and members", "interfaces/instance-members", "symbol"),
        ("Field assignments and annotations", "interfaces/assignments", "symbol"),
        ("Exported object members", "interfaces/singletons", "symbol"),
        ("Extension contracts", "interfaces/extensions", "contract"),
        ("Extension tests and fixtures", "interfaces/extension-tests", "symbol"),
        ("Protocol hooks", "interfaces/hooks", "symbol"),
        ("Intermediate results", "interfaces/intermediates", "contract"),
        ("Interchange objects", "interfaces/interchange", "contract"),
        ("Settings", "interfaces/options", "contract"),
        ("Dtype spellings", "interfaces/dtypes", "contract"),
        ("Frequency forms", "interfaces/frequencies", "contract"),
        ("Expression forms", "interfaces/expressions", "contract"),
        ("CSV missing tokens", "interfaces/missing", "contract"),
        ("Parameter choices", "interfaces/choices", "contract"),
    ):
        names = set()
        for row in rows(name):
            if name == "interfaces/class-scan":
                names.add(row["owner"] + "." + row["name"])
            elif name == "interfaces/instance-members":
                if not row["name"].startswith("_") and row["resolution"] != "dynamic":
                    names.add(row["owner"] + "." + row["name"])
            elif row[key]:
                names.add(row[key])
        reviews = checked(names)
        title = link(PAGE, label, name + ".csv")
        lines.append(
            f"| {title} | {len(names)} | {len(names & mapping.keys())} | {len(names & public)} | {len(reviews)} |"
        )

    lines.extend(
        [
            "",
            "The Sphinx row uses resolved targets. The class scan includes inherited accessors that can reject the receiver. The instance row covers named nonprivate attributes with a static binding. Data labels and user registrations use the [selection](indexing.md) and [extension](../reference/extensions.md) contracts. The choice row uses explicit review targets. Blank choice links mark a nullable annotation without another finite alternative.",
            "",
            '<a id="reference"></a>',
            "",
            "## Reference topics",
            "",
            "| Topic | Table placements | Distinct names | Indexed | Reviews |",
            "| --- | ---: | ---: | ---: | ---: |",
        ]
    )
    topics = defaultdict(list)
    for row in table("manual"):
        topics[(row["chapter"], row["topic"])].append(row["symbol"])
    for (chapter, title), items in topics.items():
        names = set(items)
        title = link(PAGE, title, "reference/" + chapter + ".md")
        lines.append(
            f"| {title} | {len(items)} | {len(names)} | {len(names & api.keys())} | {len(checked(names))} |"
        )

    lines.extend(
        [
            "",
            '<a id="namespaces"></a>',
            "",
            "## Namespaces",
            "",
            "Visible combines the [namespace walk](namespaces.csv), declared exports and selected lazy spellings. The declared column uses `__all__`. A module can hold imports that pandas does not designate as public.",
            "",
            "| Module | Visible | Declared | Indexed | Public |",
            "| --- | ---: | ---: | ---: | ---: |",
        ]
    )
    visible = defaultdict(set)
    exports = defaultdict(set)
    for row in table("namespaces"):
        visible[row["module"]].add(row["module"] + "." + row["name"])
    for row in table("exports"):
        exports[row["module"]].add(row["symbol"])
    for module in sorted(row["module"] for row in table("modules")):
        names = visible[module]
        checked(names)
        title = link(PAGE, code(module), "modules/" + module + ".md")
        lines.append(
            f"| {title} | {len(names)} | {len(exports[module])} | {len(names & api.keys())} | {len(names & public)} |"
        )

    lines.extend(
        [
            "",
            '<a id="objects"></a>',
            "",
            "## Classes and accessors",
            "",
            "The directory column combines nonprivate class and base names. The public column includes inherited methods, properties, protocol hooks, instance fields and [conditional fields](assignments.csv). The reviews column uses the public member locations for that owner.",
            "",
            "| Owner | Directory | Indexed from directory | Public members | Reviews |",
            "| --- | ---: | ---: | ---: | ---: |",
        ]
    )
    direct = defaultdict(set)
    members = defaultdict(set)
    for row in table("class-scan"):
        direct[row["owner"]].add(row["owner"] + "." + row["name"])
    for name, r in api.items():
        if r["owner"] and r["owner"] in public and name in public:
            members[r["owner"]].add(name)
    for name in sorted(direct.keys() | members.keys()):
        owner = api[name]
        module = owner["module"]
        folder = module.removeprefix("pandas.")
        path = "objects/" + folder + "/" + name.removeprefix(module + ".") + ".md"
        title = link(PAGE, code(name), path)
        names = direct[name]
        checked(names)
        lines.append(
            f"| {title} | {len(names)} | {len(names & api.keys())} | {len(members[name])} | {len(checked(members[name]))} |"
        )
    return "\n".join(lines) + "\n"


def collect(c):
    c.put(PAGE, report(c.files.__getitem__))


def verify(root):
    def load(name):
        return (root / name).read_text(encoding="utf-8")

    if load(PAGE) != report(load):
        raise ValueError("Public coverage tables differ from discovery evidence")
