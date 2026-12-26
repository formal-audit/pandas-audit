"""Extract Sphinx reference order, object pages, declarations and redirects."""

from __future__ import annotations

import hashlib
import posixpath
import re
import zipfile
import zlib
from collections import defaultdict
from urllib.parse import unquote, urlsplit

from .model import DOCS, GITHUB, clean

INV_HASH = "2df2f1c6e698abe5c2535e3aee2cef891b89257214fdc660264c586b4f580a8a"


def inventory(data):
    if hashlib.sha256(data).hexdigest() != INV_HASH:
        raise ValueError("Expected the objects.inv from the pandas 3.1.2 HTML archive")
    for record in zlib.decompress(data.split(b"\n", 4)[4]).decode().splitlines():
        name, role, priority, url, _ = record.split(maxsplit=4)
        if not role.startswith("py:"):
            continue
        if url.endswith("$"):
            url = url[:-1] + name
        anchor = url.partition("#")[2].removeprefix("module-")
        yield name, role, priority, DOCS + url, anchor


def text(el):
    return clean(el.text_content()).removesuffix("#").strip()


def sections(item):
    heads = []
    for parent in reversed(list(item.iterancestors("section"))):
        tags = parent.xpath("./h1|./h2|./h3|./h4|./h5|./h6")
        if tags:
            heads.append(text(tags[0]))
    return heads


def chapters(c, article):
    for link in article("reference/index.html").xpath('.//li[@class="toctree-l1"]/a'):
        url = link.get("href")
        page = url.split(".")[0]
        c.chapters.setdefault(page, []).append((text(link), DOCS + "reference/" + url))
    for chapter, titles in c.chapters.items():
        body = article("reference/" + chapter + ".html")
        for row in body.xpath(".//tr[td]"):
            heads = sections(row)
            titles_seen = {key for key, url in titles}
            if heads[0] not in titles_seen:
                raise ValueError((chapter, heads))
            names = row.xpath('./td[1]//a[starts-with(@title,"pandas.")]/@title')
            if chapter == "aliases":
                names = row.xpath("./td[1]//dt/@id")
            if not names:
                if row.xpath('ancestor::table[contains(@class,"autosummary")]'):
                    raise ValueError((chapter, text(row[0])))
                continue
            section = " / ".join(heads[1:]) or heads[0]
            for name in names:
                e = c[name]
                if not e.page:
                    e.page = "reference/" + chapter + ".md"
                    e.topic, e.section = heads[0], section
                e.origins.add("reference")
                c.placements.append(
                    (name, chapter, heads[0], section, e.reference, e.page)
                )


def field_lists(dt):
    """Read type labels only. Descriptions and doctests stay on the manual page."""
    dd = dt.getnext()
    if dd is None:
        return
    for section in dd.xpath('./dl[contains(@class,"field-list")]/dt'):
        category = text(section).rstrip(":")
        body = section.getnext()
        labels = body.xpath("./dl/dt")
        if not labels:
            for elem in body.xpath("./p/strong[1] | ./p/cite[1]"):
                yield category, "", text(elem)
        for elem in labels:
            name = ", ".join(text(x) for x in elem.xpath("./strong"))
            cls = elem.xpath('./span[@class="classifier"]')
            if cls:
                if not name:
                    name = clean(elem.text or "")
                annotation = ": ".join(text(x) for x in cls)
            elif category in ("Parameters", "Other Parameters", "Attributes"):
                name, annotation = name or text(elem), ""
            else:
                name, annotation = "", text(elem)
            yield category, name, annotation


def details(c, article):
    calls, examples, tables, alerts = [], [], [], []
    fields = defaultdict(list)
    alternatives = []
    for e in list(c.entries.values()):
        if e.role in {"py:module", "py:type"} or e.symbol != e.reference.split("#")[-1]:
            continue
        filename, anchor = e.reference.removeprefix(DOCS).split("#")
        body = article(filename)
        declarations = body.xpath(".//dt[@id=$anchor]", anchor=anchor)
        if not declarations:
            raise ValueError("Missing Sphinx declaration " + e.symbol)
        for decl in declarations:
            label = text(decl).replace("[source]", "").strip()
            calls.append((e.symbol, "manual", label, e.reference))
            links = decl.xpath(".//a[contains(@href,'/blob/')]/@href")
            if links and links[0].startswith(GITHUB):
                e.manual_source = links[0][len(GITHUB) :].split("-L")[0]
            fields[e.symbol].extend(field_lists(decl))
            params = decl.getnext().xpath(
                './dl[contains(@class,"field-list")]/dt[starts-with(normalize-space(.),"Parameters")]/following-sibling::dd[1]/dl/dt'
            )
            for item in params:
                for name in item.xpath("./strong/text()"):
                    if name in {"engine_kwargs", "sheet_name"}:
                        continue
                    for label in item.getnext().xpath("./ul/li/p[1]|./dl/dt"):
                        words = text(label).translate(str.maketrans("‘’“”", "''\"\""))
                        if m := re.match(
                            r"""^['"]([^'"]+)['"](?:\s+or\s+['"]([^'"]+)['"])?""", words
                        ):
                            alternatives.extend(
                                (e.symbol, name, repr(w)) for w in m.groups() if w
                            )
        if body.xpath(
            './/p[@class="rubric" and starts-with(.,"Example")] | .//div[contains(@class,"doctest")]'
        ):
            examples.append((e.symbol, e.reference))
        for block in body.xpath(
            './/*[contains(@class,"deprecated") or contains(@class,"versiondeprecated")]'
        ):
            alerts.append((e.symbol, "deprecation", e.reference))
        for tr in body.xpath('.//table[contains(@class,"autosummary")]//tr[td]'):
            labels = tr.xpath('preceding::p[@class="rubric"][1]/text()')
            group = clean(labels[0]) if labels else ""
            if group not in ("Methods", "Attributes"):
                continue
            linked = tr.xpath('./td[1]//a[starts-with(@title,"pandas.")]/@title')
            leaf = text(tr[0]).partition("(")[0].strip()
            if not leaf.isidentifier():
                raise ValueError((e.symbol, group, leaf))
            symbol = e.symbol + "." + leaf
            tables.append(
                (symbol, e.symbol, group, linked[0] if linked else "", e.reference)
            )
            c.add(
                symbol,
                "table",
                scope="documented",
                owner=e.symbol,
                reference=e.reference,
            )
    c.info.update(fields=fields, manual_calls=calls, alternatives=alternatives)
    c.csv("interfaces/examples.csv", "symbol reference", examples)
    c.csv(
        "interfaces/class-tables.csv", "symbol owner section linked reference", tables
    )
    c.csv("interfaces/deprecations.csv", "symbol category reference", alerts)
    c.csv(
        "interfaces/fields.csv",
        "symbol category position name declaration",
        (
            (name, kind, index, field, decl)
            for name, items in fields.items()
            for index, (kind, field, decl) in enumerate(items, 1)
        ),
        ordered=True,
    )


def redirects(c, archive, filenames):
    from lxml import html

    rows = []
    for path in sorted(archive.namelist()):
        if (
            not path.startswith("reference/api/")
            or not path.endswith(".html")
            or path in filenames
        ):
            continue
        doc = html.fromstring(archive.read(path))
        link = doc.xpath(
            '//meta[translate(@http-equiv,"REFSH","refsh")="refresh"]/@content'
        )
        if not link:
            raise ValueError("Unclassified manual page " + path)
        destination = link[0].partition("=")[2]
        target = posixpath.normpath(
            posixpath.join("reference/api", urlsplit(destination).path)
        )
        key = posixpath.basename(path).removesuffix(".html")
        name = posixpath.basename(target).removesuffix(".html")
        status = (
            "resolved"
            if target in filenames
            else "redirect"
            if target in archive.NameToInfo
            else "absent"
        )
        rows.append((key, name, DOCS + path, DOCS + target, status))
        if key.startswith("pandas.core.") or name not in c.entries:
            continue
        if key not in c.entries:
            c.add(key, "redirect", scope="documented", reference=c[name].reference)
        else:
            c[key].origins.add("redirect")
    c.csv(
        "interfaces/redirects.csv", "symbol target reference destination status", rows
    )


def guides(c, archive):
    """Index links to the API from the user guide, tutorials and extension guide."""
    from lxml import html

    rows = []
    for path in sorted(archive.namelist()):
        if not path.startswith(
            ("user_guide/", "getting_started/", "development/")
        ) or not path.endswith(".html"):
            continue
        body = html.fromstring(archive.read(path).decode("utf-8"))
        for link in body.xpath('//article//a[contains(@href,"reference/api/")]'):
            target = urlsplit(link.get("href"))
            name = unquote(posixpath.basename(target.path)).removesuffix(".html")
            if name not in c.entries:
                continue
            anchor = next(
                (x.get("id") for x in link.iterancestors("section") if x.get("id")), ""
            )
            rows.append((name, DOCS + path + ("#" + anchor if anchor else "")))
    c.csv("interfaces/guides.csv", "symbol reference", rows)


def collect(c, path):
    from lxml import html

    with zipfile.ZipFile(path) as archive:

        def article(filename):
            content = archive.read(filename).decode("utf-8")
            return html.fromstring(content).xpath("//article")[0]

        entries = list(inventory(archive.read("objects.inv")))
        filenames = set()
        for name, role, priority, url, canonical in entries:
            file, anchor = url.removeprefix(DOCS).split("#")
            if f'id="{anchor}"'.encode() not in archive.read(file):
                raise ValueError("Unresolved fragment " + url)
            filenames.add(file)
            if name.startswith("pandas._"):
                continue
            e = c.add(name, "inventory", scope="documented", role=role, reference=url)
            if canonical != name:
                e.alias = canonical
        c.csv(
            "interfaces/inventory.csv",
            "symbol role priority reference target",
            entries,
            ordered=True,
        )
        chapters(c, article)
        details(c, article)
        redirects(c, archive, filenames)
        guides(c, archive)
        c.csv(
            "interfaces/manual.csv",
            "symbol chapter topic section reference page",
            c.placements,
            ordered=True,
        )
