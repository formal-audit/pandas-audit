"""Rebuild the pandas review map from pinned release inputs without changing reviews."""

from __future__ import annotations

import argparse
import importlib.metadata
import os
import platform
import shutil
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path

from auditlib import build, manifest, wheels
from auditlib.model import DOCS, NUMPY, ROOT, TAG, VERSION, read, sha256

MANUAL = {
    "file": "pandas.zip",
    "type": "manual",
    "bytes": "34068730",
    "url": DOCS + "pandas.zip",
    "sha256": "46b9e62c68473ec81ffaf4d5b014bb9a6423953bcd776ebe34d17166c1e48486",
}
DEFAULT = Path.home() / ".local/state/agent-scratch/pandas-audit/archives"


def inputs(directory, download, check_wheels):
    records = [MANUAL, *read(ROOT / "release/artifacts.csv")]
    for row in records:
        if row["type"] == "bdist_wheel" and not check_wheels:
            continue
        name = row["file"]
        if Path(name).name != name or not row["url"].startswith(
            ("https://files.pythonhosted.org/", "https://pandas.pydata.org/")
        ):
            raise ValueError("Unrecognized input " + name)
        path = directory / name
        if download and not path.exists():
            with (
                urllib.request.urlopen(row["url"], timeout=120) as response,
                tempfile.NamedTemporaryFile(dir=directory) as tmp,
            ):
                shutil.copyfileobj(response, tmp)
                tmp.flush()
                if sha256(Path(tmp.name)) != row["sha256"]:
                    raise ValueError("Download differs from pinned release " + name)
                tmp.seek(0)
                with path.open("xb") as f:
                    shutil.copyfileobj(tmp, f)
        if not path.is_file():
            raise ValueError(
                f"Missing {path}. Supply the cached file or use --download."
            )
        if path.stat().st_size != int(row["bytes"]) or sha256(path) != row["sha256"]:
            raise ValueError("Release input mismatch " + str(path))


def environment():
    for line in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines():
        name, version = line.split("==")
        try:
            observed = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            observed = "absent"
        if version != observed:
            raise ValueError(f"Expected {name} {version}, found {observed}")
    if (
        platform.python_version() != "3.14.10"
        or platform.machine() != "x86_64"
        or sys.platform != "linux"
    ):
        raise ValueError("The reference profile uses CPython 3.14.10 on Linux x86_64")
    configs = [
        key
        for key in os.environ
        if key.startswith("PANDAS_FUTURE") or key == "PANDAS_COPY_ON_WRITE"
    ]
    if configs:
        raise ValueError(
            "Use default settings for generation. Unset " + ", ".join(configs)
        )
    import numpy as np
    import pandas as pd

    if (pd.__version__, pd.__git_version__, np.__version__) != (VERSION, TAG, NUMPY):
        raise ValueError("Unexpected pandas or NumPy build")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--artifacts", type=Path, default=DEFAULT, help="Directory of release archives"
    )
    parser.add_argument(
        "--download",
        action="store_true",
        help="Fetch missing archives and verify their digests",
    )
    parser.add_argument(
        "--wheels",
        action="store_true",
        help="Verify the PyPI wheel inventory and normalized payloads",
    )
    parser.add_argument(
        "--emit",
        type=Path,
        help="Write the generated map to a new directory for inspection",
    )
    args = parser.parse_args(argv)
    if args.emit and args.emit.exists():
        parser.error("The output directory must be unused")
    os.environ["MPLBACKEND"] = "Agg"
    environment()
    root = args.artifacts.expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)
    inputs(root, args.download, args.wheels)
    if args.wheels:
        observed = wheels.manifest(root)
        if observed != (ROOT / "release/wheel-files.csv").read_text(encoding="utf-8"):
            raise ValueError("Wheel payload mismatch")
    with tempfile.TemporaryDirectory(dir=root, prefix="verify-") as scratch:
        with tarfile.open(root / f"pandas-{VERSION}.tar.gz", "r:gz") as archive:
            archive.extractall(scratch, filter="data")
        c = build.generate(Path(scratch) / f"pandas-{VERSION}", root / MANUAL["file"])
    c.put(manifest.MANIFEST, manifest.generate(c, ROOT))
    if args.emit:
        build.emit(c, args.emit)
        print(f"Generated map in {args.emit}")
        return
    different = []
    for name, expected in c.files.items():
        path = ROOT / name
        if (
            not path.is_file()
            or manifest.normalize(name, path.read_text(encoding="utf-8")) != expected
        ):
            different.append(name)
    if different:
        raise ValueError("Regeneration mismatch in " + ", ".join(sorted(different)))
    print("The release inputs reproduce the map.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, tarfile.TarError) as exc:
        sys.exit(str(exc))
