"""Offline coverage, source, checklist, navigation and inventory checks."""

from __future__ import annotations

import csv
import posixpath
import re
import zipfile
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote

from . import ledger, manifest
from .lookup import CHECK, PUBLIC, path, records, states
from .model import API_FIELDS, DOCS, GITHUB, ROOT, SCOPES, read
from .reference import inventory

ID = re.compile(r'<a id="([^"]+)"></a>')
LINK = re.compile(r"\]\(([^)\s]+)\)")
BOX = re.compile(r"^- \[([ xX])\] ", re.MULTILINE)
DIRECTORIES = (
    "reference",
    "interfaces",
    "objects",
    "modules",
    "implementation",
    "native",
    "kernels",
    "examples",
    "release",
)


def require(ok, label):
    if not ok:
        raise ValueError(label)


def same(a, b, label):
    diff = set(a) ^ set(b)
    if diff:
        raise ValueError(label + " mismatch " + repr(sorted(diff)[:6]))


def unique(rows, column):
    result = {}
    for row in rows:
        name = row[column]
        require(
            name and name not in result, "Duplicate or empty " + column + " " + name
        )
        result[name] = row
    return result


def verify_inventory(file, root=ROOT):
    if zipfile.is_zipfile(file):
        with zipfile.ZipFile(file) as archive:
            data = archive.read("objects.inv")
    else:
        data = Path(file).read_bytes()
    expected = list(inventory(data))
    with (root / "interfaces/inventory.csv").open(encoding="utf-8", newline="") as f:
        rows = csv.reader(f)
        next(rows)
        require([tuple(row) for row in rows] == expected, "Manual inventory differs")
    print("The Sphinx inventory matches the reference map.")


def source(link, limits):
    if not link:
        return
    file, sep, line = link.partition("#L")
    require(file in limits, "Unknown release path " + link)
    if sep:
        require(
            line.isdigit() and 0 < int(line) <= max(limits[file], 1),
            "Invalid source position " + link,
        )


def check_pages(root, expected, limits):
    files = {"README.md", "guide.md"}
    for folder in DIRECTORIES:
        files.update(
            p.relative_to(root).as_posix() for p in (root / folder).rglob("*.md")
        )
    require(
        len(files) == len({s.casefold() for s in files}),
        "Case-insensitive filename collision",
    )
    anchors = {}
    boxes = set()
    links = []
    edges = defaultdict(set)
    for name in sorted(files):
        data = (root / name).read_text(encoding="utf-8")
        require(data.startswith("# "), "Untitled page " + name)
        tags = ID.findall(data)
        require(len(tags) == len(set(tags)), "Duplicate anchor on " + name)
        anchors[name] = set(tags)
        actual = states(data)
        require(
            len(BOX.findall(data)) == len(CHECK.findall(data)),
            "Unanchored checkbox on " + name,
        )
        boxes.update(name + "#" + anchor for anchor in actual)
        prose = re.sub(r"```.*?```", "", data, flags=re.DOTALL)
        prose = re.sub(r"`[^`\n]*`", "", prose)
        for dest in LINK.findall(prose):
            if dest.startswith(GITHUB):
                source(dest.removeprefix(GITHUB), limits)
            elif not dest.startswith(("https://", "http://")):
                filename, _, fragment = unquote(dest).partition("#")
                target = (
                    posixpath.normpath(
                        posixpath.join(posixpath.dirname(name), filename)
                    )
                    if filename
                    else name
                )
                require(
                    not target.startswith(("/", "../")) and (root / target).is_file(),
                    f"Broken link from {name} to {dest}",
                )
                edges[name].add(target)
                if fragment:
                    links.append((name, target, fragment))
    same(expected, boxes, "Checklist locations")
    for name, target, fragment in links:
        if target.endswith(".py") and fragment.startswith("L"):
            require(
                fragment[1:].isdigit()
                and int(fragment[1:])
                <= len((root / target).read_text(encoding="utf-8").splitlines()),
                "Code position " + target,
            )
        else:
            require(
                fragment in anchors.get(target, set()),
                f"Broken fragment from {name} to {target}#{fragment}",
            )
    visited = set()
    pending = ["README.md"]
    while pending:
        name = pending.pop()
        if name in visited:
            continue
        visited.add(name)
        pending.extend(edges[name] - visited)
    same(files, visited & files, "Unreachable pages")
    return anchors


def api_index(root, limits):
    raw = read(root / "api.csv")
    require(list(raw[0]) == API_FIELDS.split(), "Unexpected API header")
    api = unique(raw, "symbol")
    expected = {}
    for name, e in api.items():
        require(
            name == "pandas" or name.startswith("pandas."), "Unexpected path " + name
        )
        require(
            e["kind"]
            and e["scope"] in SCOPES
            and e["origin"]
            and e["topic"]
            and e["section"],
            "Incomplete API entry " + name,
        )
        require(
            e["module"] in api and api[e["module"]]["kind"] == "module",
            "Missing module for " + name,
        )
        if e["owner"]:
            require(
                e["owner"] in api and name.startswith(e["owner"] + "."),
                "Invalid owner for " + name,
            )
        require(e["progress"] in api, "Missing review owner " + name)
        main = api[e["progress"]]
        require(
            main["progress"] == main["symbol"]
            and path(main) == path(e)
            and (e["scope"] not in PUBLIC or main["scope"] in PUBLIC),
            "Inconsistent shared progress " + name,
        )
        if name == e["progress"]:
            require(path(e) not in expected, "Duplicate review " + path(e))
            expected[path(e)] = name
        target = name
        chain = set()
        while api[target]["alias"]:
            require(target not in chain, "Circular alias " + name)
            chain.add(target)
            target = api[target]["alias"]
            require(target in api, "Missing alias target " + target)
        if e["availability"] == "unresolved":
            require(
                e["scope"] == "compatibility" and not e["source"],
                "Unresolved public name " + name,
            )
        else:
            require(e["availability"] and e["source"], "Unlocated interface " + name)
        source(e["source"], limits)
        source(e["tests"], limits)
        if e["reference"]:
            require(e["reference"].startswith(DOCS), "Unexpected reference " + name)
    return api, expected


def check_coverage(root, api, targets):
    def table(name):
        return records(root, "interfaces/" + name)

    owners = {r["symbol"] for r in api.values() if r["scope"] in PUBLIC}
    same(
        (
            r["symbol"]
            for r in table("inventory")
            if not r["symbol"].startswith("pandas._")
        ),
        (name for name, e in api.items() if e["role"]),
        "Inventory names",
    )
    for row in table("inventory"):
        require(row["target"] in owners, "No public inventory target " + row["symbol"])
    for row in table("manual"):
        name = row["symbol"]
        require(
            name in owners
            and row["page"] == api[name]["page"]
            and row["reference"] == api[name]["reference"],
            "Manual placement " + name,
        )
    same(
        (r["symbol"] for r in table("manual")),
        (name for name, e in api.items() if "reference" in e["origin"].split()),
        "Reference coverage",
    )
    for table_name in (
        "release/api-tests",
        "interfaces/exports",
        "interfaces/class-tables",
    ):
        for row in records(root, table_name):
            require(row["symbol"] in owners, "Missing public path " + str(row))
    modules = {row["module"] for row in table("modules")}
    for row in table("exports"):
        name = row["symbol"]
        if api[name]["kind"] == "module":
            require(name in modules, "Unvisited module export " + name)
    singletons = set()
    for row in table("singletons"):
        name = row["symbol"]
        require(
            name == row["owner"] + "." + row["member"]
            and name in owners
            and row["progress"] == api[name]["progress"],
            "Missing exported object member " + name,
        )
        singletons.add(name)
    same(
        singletons,
        (name for name, row in api.items() if "singleton" in row["origin"].split()),
        "Exported object members",
    )
    optional = set()
    for row in table("extensions"):
        name = row["contract"]
        provider = row["provider"]
        require(
            row["symbol"] in owners
            and (name in owners or name in targets)
            and provider in owners
            and row["source"] == api[provider]["source"]
            and row["reference"].startswith(DOCS),
            "Missing extension contract " + name,
        )
        if name in targets:
            require(targets[name]["target"] == provider, "Extension provider " + name)
            optional.add(name)
    same(
        optional,
        (name for name, row in targets.items() if row["group"] == "extensions"),
        "Optional extension hooks",
    )
    suite = unique(table("extension-tests"), "symbol")
    same(
        suite,
        (name for name in owners if name.startswith("pandas.tests.extension")),
        "Extension testing paths",
    )
    for name, row in suite.items():
        fields = set(row["fixture_names"].split())
        local = set(row["class_fixtures"].split())
        direct = set(row["parametrized"].split())
        require(
            row["progress"] == api[name]["progress"]
            and row["source"] == api[name]["source"]
            and (fields | local | direct) <= set(row["parameters"].split())
            and not (fields & local or direct & (fields | local)),
            "Extension test binding " + name,
        )
        for arg in fields:
            fixture = "pandas.tests.extension.conftest." + arg
            require(
                suite.get(fixture, {}).get("role") in {"fixture", "required fixture"},
                "Unknown fixture " + fixture,
            )
        for arg in local:
            fixture = api[name]["owner"] + "." + arg
            require(
                suite.get(fixture, {}).get("role") == "class fixture",
                "Unknown class fixture " + fixture,
            )
    for profile in ("baseline", "differences"):
        for row in records(root, "release/" + profile):
            name = row["symbol"]
            parent, _, member = name.rpartition(".")
            if row["field"] == "class member" and (
                member.startswith("_") or parent not in owners
            ):
                continue
            require(name in api or name in targets, "Missing profile path " + name)
    for row in table("namespaces"):
        name = row["module"] + "." + row["name"]
        require(name in api, "Missing namespace entry " + name)
    for row in table("class-scan"):
        name = row["owner"] + "." + row["name"]
        require(row["symbol"] == name and name in api, "Missing class member " + name)
        require(row["resolution"] == api[name]["scope"], "Class member scope " + name)
        if name not in owners:
            require(
                row["name"] == "str"
                and row["owner"].endswith("Index")
                and api[name]["kind"] == "accessor"
                and row["resolution"] == "exposed",
                "Excluded class member " + name,
            )
    for row in table("instance-members"):
        if not row["name"].startswith("_") and row["resolution"] != "dynamic":
            require(row["symbol"] in owners, "Missing instance field " + str(row))
    assigned = set()
    for row in table("assignments"):
        name = row["symbol"]
        require(
            name in owners and api[name]["availability"] == row["availability"],
            "Missing assigned field " + name,
        )
        assigned.add(name)
    require(
        all(
            name in assigned
            for name, record in api.items()
            if record["availability"] == "conditional"
        ),
        "Missing assignment",
    )
    same(
        (r["owner"] + "." + r["name"] for r in table("members")),
        (name for name, r in api.items() if r["owner"]),
        "Member records",
    )
    intermediate = set()
    for row in table("intermediates"):
        require(
            row["symbol"] in owners
            and (row["contract"] in owners or row["contract"] in targets),
            "Missing result member " + str(row),
        )
        intermediate.add(row["contract"])
    require(
        all(
            t["contract"] in intermediate
            for t in targets.values()
            if t["group"] == "intermediates"
        ),
        "Missing result provider",
    )
    deferred = set()
    for row in table("deferred"):
        name, provider, binding = row["contract"], row["provider"], row["binding"]
        require(
            provider in owners
            and binding in owners
            and row["source"] == api[binding]["source"]
            and (name in owners or name in targets),
            "Missing deferred binding " + name,
        )
        if name in targets:
            require(
                targets[name]["group"] == "deferred"
                and targets[name]["owner"] == row["symbol"],
                "Deferred owner " + name,
            )
        receiver = row["receiver"]
        if name == "pandas.qcut(x=Expression)":
            require(
                receiver == "pandas.api.typing.Expression" and binding == "pandas.qcut",
                "Deferred qcut",
            )
        else:
            require(
                receiver in {"pandas.Series", "pandas.DataFrame"}
                and provider.startswith(receiver + ".")
                and name == "pandas.api.typing.Expression" + provider[len(receiver) :]
                and binding
                == (
                    name
                    if name in owners
                    else "pandas.api.typing.Expression.__getattr__"
                ),
                "Deferred receiver " + name,
            )
        deferred.add((name, provider))
    expect = {
        ("pandas.api.typing.Expression" + name[len(base) :], name)
        for name in owners
        for base in ("pandas.Series", "pandas.DataFrame")
        if (api[name]["owner"] == base or api[name]["owner"].startswith(base + "."))
        and not name.rpartition(".")[2].startswith("_")
    }
    expect.add(("pandas.qcut(x=Expression)", "pandas.qcut"))
    same(deferred, expect, "Deferred providers")
    for name, row in targets.items():
        if row["group"] == "deferred":
            require(
                (name, row["target"]) in deferred and row["scope"] == "protocol",
                "Deferred target " + name,
            )
    exchange = {name for name, row in targets.items() if row["group"] == "interchange"}
    same((r["contract"] for r in table("interchange")), exchange, "Interchange fields")
    for row in table("interchange"):
        review = targets[row["contract"]]
        require(
            row["symbol"] == review["owner"]
            and review["scope"] == "protocol"
            and row["source"] == review["source"]
            and row["provider"]
            and row["protocol"],
            "Interchange binding " + row["contract"],
        )
    for row in table("producers"):
        require(
            row["symbol"] in owners and row["target"] in owners,
            "Unknown result provider " + row["symbol"],
        )
    for row in table("conditions"):
        key = row["contract"]
        require(
            key in targets
            and targets[key]["owner"] == row["symbol"]
            and row["symbol"] in owners
            and row["target"] in owners
            and targets[key]["target"] == row["target"]
            and row["relation"] in {"result", "mapping value", "iterator element"},
            "Conditional provider " + key,
        )
    for row in table("choices"):
        if row["contract"]:
            require(row["contract"] in targets, "Missing choice " + str(row))
            target = targets[row["contract"]]
            require(
                target["owner"] == row["symbol"]
                and target["scope"] == api[row["symbol"]]["scope"],
                "Choice scope " + row["contract"],
            )
        else:
            require(row["value"] == "None", "Unexpected unlinked choice " + str(row))
    for n in (
        "options",
        "frequencies",
        "dtypes",
        "missing",
        "trials",
        "plotting",
        "expressions",
        "results",
    ):
        for r in table(n):
            require(
                r["contract"] in targets,
                "Missing contract in " + n + " " + r["contract"],
            )
    same(
        (r["contract"] for r in table("expressions")),
        (k for k, t in targets.items() if t["group"] == "expressions"),
        "Expression forms",
    )
    for n in (
        "calls",
        "returns",
        "parameters",
        "docstrings",
        "forwarded",
        "overloads",
        "guides",
        "examples",
        "positions",
        "opaque",
        "values",
        "exceptions",
        "callbacks",
        "hooks",
    ):
        for row in table(n):
            require(row["symbol"] in api, "Unknown " + n + " owner " + row["symbol"])
    same(
        (r["symbol"] for r in table("unresolved")),
        (name for name, e in api.items() if e["availability"] == "unresolved"),
        "Unresolved names",
    )
    same((r["symbol"] for r in table("locations")), api, "Locations")
    same(
        (r["symbol"] for r in table("aliases")),
        (k for k, e in api.items() if e["alias"]),
        "Alias records",
    )
    same(
        (r["symbol"] for r in table("test-links")),
        (k for k, e in api.items() if e["tests"]),
        "Test lead records",
    )
    for r in table("test-links"):
        require(
            r["target"] in api and r["source"] == api[r["symbol"]]["tests"],
            "Test lead mismatch " + r["symbol"],
        )
    for r in table("locations"):
        require(
            api[r["symbol"]]["source"] == r["source"], "Source mismatch " + r["symbol"]
        )


def validate(root=ROOT):
    files = manifest.verify(root)
    ledger.verify(root)
    csv_paths = {
        path.relative_to(root).as_posix()
        for folder in DIRECTORIES
        for path in (root / folder).rglob("*.csv")
    }
    csv_paths.add("api.csv")
    same(
        csv_paths,
        {f for f in files if f.endswith(".csv")} | {manifest.MANIFEST},
        "Release tables",
    )
    limits = {
        row["source"]: int(row["lines"])
        for table in ("implementation/files", "release/test-files")
        for row in records(root, table)
    }
    limits["meson.options"] = 1
    api, expected = api_index(root, limits)
    targets = unique(read(root / "interfaces/targets.csv"), "contract")
    for name, t in targets.items():
        require(
            name not in api
            and t["owner"] in api
            and (not t["target"] or t["target"] in api),
            "Unlinked contract " + name,
        )
        require(
            t["kind"] and t["group"] and t["scope"] in SCOPES and t["evidence"],
            "Incomplete contract " + name,
        )
        require(path(t) not in expected, "Duplicate contract location " + path(t))
        expected[path(t)] = name
        source(t["source"], limits)
    check_coverage(root, api, targets)
    for table in (
        "intermediates",
        "forwarded",
        "assignments",
        "docstrings",
        "extensions",
    ):
        for row in records(root, "interfaces/" + table):
            source(row["source"], limits)
    for row in records(root, "implementation/definitions"):
        require(path(row) not in expected, "Duplicate definition location " + path(row))
        require(
            0 < int(row["first"]) <= int(row["last"]) <= limits[row["file"]],
            "Invalid source span " + row["name"],
        )
        expected[path(row)] = row["name"]
    for row in records(root, "interfaces/references"):
        require(row["symbol"] in api, "Unknown call target " + row["symbol"])
        source(row["source"], limits)
    for n in ("kernels/dispatch", "kernels/loops", "native/capsules", "native/cython"):
        for row in records(root, n):
            require(
                row["contract"] in targets,
                "Missing low-level contract " + row["contract"],
            )
            for col in ("site", "source", "header", "assignment"):
                source(row.get(col, ""), limits)
    for table in ("examples/cases", "interfaces/trials", "interfaces/instances"):
        for row in records(root, table):
            name, sep, line = row["example"].partition("#L")
            require(
                row["symbol"] in api and (root / name).is_file(),
                "Invalid fixture " + str(row),
            )
            if sep:
                require(
                    0
                    < int(line)
                    <= len((root / name).read_text(encoding="utf-8").splitlines()),
                    "Invalid example location " + name,
                )
    anchors = check_pages(root, expected, limits)
    for tab in ("implementation/pages", "implementation/public"):
        for row in records(root, tab):
            require(
                row["anchor"] in anchors.get(row["page"], set()),
                "Missing source target " + path(row),
            )
    print("Release evidence, public paths, checkboxes and links agree.")
