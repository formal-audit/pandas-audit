"""Read installed package files across the full PyPI release."""

from __future__ import annotations

import hashlib
import re
import zipfile
from collections import defaultdict

from .model import ROOT, VERSION, read, sha256


def wheel_key(path):
    return path.name.split("-", 3)[3].split(".")[0]


def normalize(path):
    if path.endswith((".so", ".pyd", ".dll", ".dylib")):
        return re.sub(
            r"(\.(?:cpython-|cp[0-9]|abi3).*?)?\.(?:so|pyd|dll|dylib)$", ".native", path
        )
    return path


def scan(path):
    payload = {}
    with zipfile.ZipFile(path) as z:
        for name in sorted(z.namelist()):
            if not name.startswith("pandas/") or name.endswith("/"):
                continue
            key = normalize(name)
            if key in payload:
                raise ValueError((path, key, name))
            if key.endswith(".native"):
                digest = "binary"
            else:
                digest = hashlib.sha256(
                    z.read(name).replace(b"\r\n", b"\n")
                ).hexdigest()
            payload[key] = digest
        meta = next(n for n in z.namelist() if n.endswith(".dist-info/METADATA"))
        hooks = [
            n
            for n in z.namelist()
            if n.endswith(".dist-info/entry_points.txt") or ".data/scripts/" in n
        ]
        if len(hooks) != 1 or not hooks[0].endswith(".dist-info/entry_points.txt"):
            raise ValueError((path, hooks))
        if z.read(hooks[0]).decode().strip().splitlines() != [
            "[pandas_plotting_backends]",
            "matplotlib = pandas:plotting._matplotlib",
        ]:
            raise ValueError("Unexpected plotting entry point in " + path.name)
        if "Version: " + VERSION not in z.read(meta).decode():
            raise ValueError(path)
    return payload


def validate(location):
    for row in read(ROOT / "release/artifacts.csv"):
        path = location / row["file"]
        if path.suffix == ".whl":
            if (
                path.stat().st_size != int(row["bytes"])
                or sha256(path) != row["sha256"]
            ):
                raise ValueError(str(path))
            yield path


def compare(location):
    wheels = sorted(validate(location))
    payloads = {wheel_key(p): scan(p) for p in wheels}
    if len(wheels) != len(payloads):
        raise ValueError("Ambiguous profile ID")
    return payloads


def manifest(location):
    from .model import table

    data = compare(location)
    if "cp314-manylinux_2_24_x86_64" not in data:
        raise ValueError("Missing reference wheel")
    groups = defaultdict(list)
    for profile, payload in data.items():
        for filename, digest in payload.items():
            if not filename.endswith(
                (
                    ".native",
                    ".py",
                    ".pyi",
                    ".pxd",
                    ".pxi",
                    ".h",
                    ".hxx",
                    ".hpp",
                    ".pyx",
                    ".typed",
                )
            ):
                continue
            if filename.startswith("pandas/.dylibs"):
                continue
            groups[filename, digest].append(profile)
    lines = []
    for (name, digest), profiles in sorted(groups.items()):
        scope = "all" if len(profiles) == len(data) else " ".join(profiles)
        kind = (
            "extension"
            if digest == "binary"
            else "declaration"
            if name.endswith((".pxd", ".pyi", ".h", ".hxx", ".hpp", ".pxi", ".pyx"))
            else "Python"
        )
        lines.append((name, kind, digest if kind != "extension" else "", scope))
    return table("normalized_path kind text_sha256 profiles", lines)
