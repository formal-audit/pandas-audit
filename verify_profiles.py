"""Compare fresh pandas imports and representative behavior across interpreters."""

from __future__ import annotations

import argparse
import inspect
import json
import os
import platform
import subprocess
import sys
import sysconfig
import warnings
from pathlib import Path

from auditlib import extension_tests
from auditlib.model import ROOT, TAG, VERSION, read, table
from auditlib.surface import module_plan, module_walk, special

MATRIX = ("cp311", "cp312", "cp313", "cp314", "cp314t", "cp315", "cp315t")
ENVIRONMENTS = {
    "default": {},
    "upcoming": {"PANDAS_FUTURE": "upcoming"},
    "legacy": {"PANDAS_FUTURE": "legacy"},
    "scalars": {"PANDAS_FUTURE_PYTHON_SCALARS": "1"},
    "copy-off": {"PANDAS_COPY_ON_WRITE": "0"},
}


def observe():
    import numpy as np
    import pandas as pd

    if pd.__version__ != VERSION or pd.__git_version__ != TAG:
        raise ValueError("Unexpected pandas version or commit")
    metadata = [
        platform.python_version(),
        bool(sysconfig.get_config_var("Py_GIL_DISABLED")),
        sys.platform,
        platform.machine(),
        pd.__version__,
        np.__version__,
    ]
    values = {}

    def put(name, field, value):
        values[(name, field)] = str(value)

    for module, _, mod in module_walk(module_plan(), optional=True):
        if isinstance(mod, ImportError):
            put(module, "resolution", type(mod).__name__)
            continue
        put(module, "resolution", mod.__name__)
        for leaf in sorted(set(dir(mod)) | set(getattr(mod, "__all__", ()))):
            if leaf.startswith("_") or leaf in {"annotations", "TYPE_CHECKING"}:
                continue
            sym = module + "." + leaf
            obj = getattr(mod, leaf)
            put(
                sym,
                "access",
                "export" if leaf in getattr(mod, "__all__", ()) else "visible",
            )
            if inspect.isclass(obj) and obj.__module__.startswith("pandas."):
                for member in dir(obj):
                    if (
                        not member.startswith("_")
                        or special(member)
                        or module == extension_tests.BASE
                        and member in extension_tests.HOOKS
                    ):
                        put(
                            sym + "." + member,
                            "class member",
                            type(inspect.getattr_static(obj, member, None)).__name__,
                        )
    for option in (
        "future.infer_string",
        "future.distinguish_nan_and_na",
        "future.python_scalars",
        "future.infer_freq_returns_offset",
        "mode.copy_on_write",
        "mode.string_storage",
    ):
        put("pandas.options." + option, "value", repr(pd.get_option(option)))
    for name, call in [
        ("Series", "inferred text"),
        ("DataFrame.style", "Jinja2"),
        ("Series.plot", "Matplotlib"),
        ("Series.iat", "integer scalar"),
        ("Series.isna", "nullable NaN"),
        ("infer_freq", "daily dates"),
        ("Series.copy", "shallow write"),
        ("api.types.pandas_dtype", "int64[pyarrow]"),
        ("Series.str", "string[pyarrow]"),
        ("Series.to_numpy", "shared buffer writable"),
    ]:

        def result(name=name, call=call):
            if name == "Series":
                arr = pd.Series(["a", None])
                return repr(arr.dtype) + " " + type(arr.array).__name__
            if name == "DataFrame.style":
                return type(pd.DataFrame({"x": [1]}).style).__name__
            if name == "Series.plot":
                return type(pd.Series([1]).plot).__name__
            if name == "Series.iat":
                return type(pd.Series([1]).iat[0]).__name__
            if name == "Series.isna":
                return pd.Series([np.nan, pd.NA], dtype="Float64").isna().tolist()
            if name == "infer_freq":
                freq = pd.infer_freq(pd.date_range("2000-01-01", periods=4))
                return type(freq).__name__ + " " + repr(freq)
            if name == "Series.copy":
                x = pd.Series([1])
                y = x.copy(deep=False)
                y.iat[0] = 3
                return [int(x.iat[0]), int(y.iat[0])]
            if name == "api.types.pandas_dtype":
                return repr(pd.api.types.pandas_dtype(call))
            if name == "Series.str":
                return type(pd.Series(["x"], dtype=call).array).__name__
            if name == "Series.to_numpy":
                return pd.Series([1]).to_numpy().flags.writeable
            raise KeyError(name)

        try:
            outcome = result()
        except (ImportError, AttributeError, TypeError, ValueError) as exc:
            outcome = type(exc).__name__
        put("pandas." + name, call, outcome)
    return metadata, sorted(
        (name, field, value) for (name, field), value in values.items()
    )


def snapshot(python, variant):
    env = {k: v for k, v in os.environ.items() if not k.startswith("PANDAS_")}
    env.update(ENVIRONMENTS[variant])
    data = subprocess.check_output(
        [str(python), str(Path(__file__).resolve()), "--observe"], env=env, text=True
    )
    metadata, rows = json.loads(data)
    return metadata, {(n, k): v for n, k, v in rows}


def changes(label, observed, base):
    for name, field in sorted(set(observed) | set(base)):
        old = base.get((name, field), "")
        new = observed.get((name, field), "")
        if new != old:
            yield label, name, field, old, new


def generate(matrix):
    profiles, delta = [], []
    meta, base = snapshot(sys.executable, "default")
    profiles.append(("default", "default", *meta))
    for label, python, variant in [
        (v, sys.executable, v) for v in ENVIRONMENTS if v != "default"
    ] + [(abi, matrix / abi / "bin/python", "default") for abi in MATRIX]:
        metadata, actual = snapshot(python, variant)
        profiles.append((label, variant, *metadata))
        delta.extend(changes(label, actual, base))
    return {
        "profiles.csv": table(
            "profile variant python free_threaded os machine pandas numpy", profiles
        ),
        "baseline.csv": table(
            "symbol field value", [(n, k, v) for (n, k), v in sorted(base.items())]
        ),
        "differences.csv": table("profile symbol field baseline observed", delta),
    }


def verify(label, python):
    root = ROOT / "release"
    profile = next(
        row for row in read(root / "profiles.csv") if row["profile"] == label
    )
    base = {(r["symbol"], r["field"]): r["value"] for r in read(root / "baseline.csv")}
    metadata, rows = snapshot(python, profile["variant"])
    expected = [
        profile[k]
        for k in ("python", "free_threaded", "os", "machine", "pandas", "numpy")
    ]
    if expected != list(map(str, metadata)):
        raise ValueError(f"{label} requires {expected}, got {metadata}")
    actual = list(changes(label, rows, base))
    saved = [
        tuple(r.values())
        for r in read(root / "differences.csv")
        if r["profile"] == label
    ]
    if saved != actual:
        raise ValueError((label, sorted(set(saved) ^ set(actual))[:5]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--observe", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument(
        "--profile", choices=(*MATRIX, *ENVIRONMENTS), default="default"
    )
    parser.add_argument(
        "--python",
        type=Path,
        default=Path(sys.executable),
        help="Interpreter for a single profile",
    )
    parser.add_argument(
        "--matrix",
        type=Path,
        help="Parent directory of the minimal cp311 through cp315t environments",
    )
    parser.add_argument(
        "--emit", type=Path, help="Write matrix evidence to an unused directory"
    )
    args = parser.parse_args()
    if args.observe:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            print(json.dumps(observe()))
        return
    if args.emit and not args.matrix:
        parser.error("--emit needs --matrix")
    if args.matrix:
        files = generate(args.matrix)
        if args.emit:
            args.emit.mkdir(parents=True, exist_ok=False)
        for name, data in files.items():
            if args.emit:
                with (args.emit / name).open("x", encoding="utf-8", newline="") as f:
                    f.write(data)
            elif (ROOT / "release" / name).read_text(encoding="utf-8") != data:
                raise ValueError("Profile mismatch in " + name)
    else:
        verify(args.profile, args.python)
    print(
        "Profile observations match."
        if not args.emit
        else f"Profile observations in {args.emit}"
    )


if __name__ == "__main__":
    main()
