"""Compare reference paths with exports, descriptors and constructed instances."""

from __future__ import annotations

import importlib
import importlib.metadata
import inspect
import warnings
from collections import defaultdict
from types import ModuleType

from . import extension_tests
from .model import API, SCOPES, UNKNOWN

# The reference treats io, util and tseries as containers for selected APIs.
MODULES = {
    "pandas": "namespace",
    "pandas.api": "namespace",
    "pandas.api.extensions": "namespace",
    "pandas.api.indexers": "namespace",
    "pandas.api.interchange": "namespace",
    "pandas.api.types": "namespace",
    "pandas.api.typing": "namespace",
    "pandas.api.typing.aliases": "namespace",
    "pandas.api.executors": "exports",
    "pandas.api.internals": "selected",
    "pandas.arrays": "exports",
    "pandas.errors": "namespace",
    "pandas.plotting": "namespace",
    "pandas.testing": "namespace",
    "pandas.tseries": "selected",
    "pandas.tseries.api": "selected",
    "pandas.tseries.frequencies": "selected",
    "pandas.tseries.holiday": "selected",
    "pandas.tseries.offsets": "exports",
    "pandas.util": "selected",
    "pandas.io": "selected",
    "pandas.io.formats": "selected",
    "pandas.io.formats.style": "selected",
    "pandas.io.json": "selected",
    "pandas.io.parsers": "selected",
    "pandas.io.parsers.readers": "selected",
    "pandas.io.stata": "selected",
    "pandas.io.sql": "selected",
    "pandas.io.pytables": "selected",
    "pandas.io.api": "selected",
    "pandas.io.clipboard": "selected",
    "pandas.io.excel": "selected",
    "pandas.io.sas": "selected",
    "pandas.util.version": "selected",
    **extension_tests.MODULES,
}

HIDDEN = {
    "pandas.api.typing": (
        "DatetimeIndexResamplerGroupby",
        "ExpandingGroupby",
        "ExponentialMovingWindowGroupby",
        "PeriodIndexResamplerGroupby",
        "RollingGroupby",
        "TimedeltaIndexResamplerGroupby",
    ),
    "pandas.util": ("Appender", "Substitution", "cache_readonly"),
}

OPERATORS = {
    "abs",
    "add",
    "and",
    "bool",
    "bytes",
    "call",
    "contains",
    "copy",
    "deepcopy",
    "delitem",
    "divmod",
    "enter",
    "eq",
    "exit",
    "float",
    "floordiv",
    "format",
    "ge",
    "getitem",
    "getstate",
    "gt",
    "hash",
    "iadd",
    "iand",
    "ifloordiv",
    "imatmul",
    "imod",
    "imul",
    "index",
    "int",
    "invert",
    "ior",
    "ipow",
    "isub",
    "iter",
    "itruediv",
    "ixor",
    "le",
    "len",
    "lshift",
    "lt",
    "matmul",
    "missing",
    "mod",
    "mul",
    "ne",
    "neg",
    "next",
    "or",
    "pos",
    "pow",
    "radd",
    "rand",
    "rdivmod",
    "reduce",
    "reduce_ex",
    "repr",
    "reversed",
    "rfloordiv",
    "rlshift",
    "rmatmul",
    "rmod",
    "rmul",
    "ror",
    "round",
    "rpow",
    "rrshift",
    "rshift",
    "rsub",
    "rtruediv",
    "rxor",
    "setitem",
    "setstate",
    "str",
    "sub",
    "truediv",
    "xor",
    "array",
    "array_function",
    "array_ufunc",
    "array_wrap",
    "arrow_array",
    "arrow_c_stream",
    "dataframe",
    "from_arrow",
    "sizeof",
    "dir",
    "setattr",
    "match_args",
    "delslice",
    "setslice",
    "req",
    "finalize",
    "getattr",
    "getnewargs",
    "getnewargs_ex",
    "replace",
    "fspath",
    "complex",
    "trunc",
    "floor",
    "ceil",
}
HOOKS = {
    "_constructor",
    "_constructor_sliced",
    "_constructor_expanddim",
    "_metadata",
    "_internal_names",
    "_internal_names_set",
    "_repr_html_",
    "_repr_latex_",
    "_repr_data_resource_",
    "_repr_mimebundle_",
    "_from_sequence",
    "_from_factorized",
    "_concat_same_type",
    "_from_sequence_of_strings",
    "_formatter",
    "_reduce",
    "_accumulate",
    "_values_for_factorize",
    "_values_for_argsort",
    "_hash_pandas_object",
    "_pad_or_backfill",
    "_explode",
    "_get_common_dtype",
    "_is_numeric",
    "_is_boolean",
    "_is_monotonic_increasing",
    "_is_monotonic_decreasing",
    "_HANDLED_TYPES",
    "_get_plot_converter",
    "_cast_pointwise_result",
    "_from_scalars",
    "_add_arithmetic_ops",
    "_add_comparison_ops",
    "_asdict",
    "_replace",
    "_fields",
    "_make",
    "__array_priority__",
    "__pandas_priority__",
}
ACCESSORS = {
    "pandas.Series",
    "pandas.DataFrame",
    "pandas.Index",
    "pandas.CategoricalIndex",
}


def qualified(obj):
    if not inspect.isclass(obj) and not inspect.isroutine(obj):
        obj = type(obj)
    return (
        getattr(obj, "__module__", "")
        + "."
        + getattr(obj, "__qualname__", type(obj).__name__)
    )


def kind(obj, member=False, raw=None):
    if isinstance(obj, ModuleType):
        return "module"
    if type(raw).__name__ == "Accessor":
        return "accessor"
    if (
        member
        and not isinstance(raw, (staticmethod, classmethod))
        and (
            isinstance(raw, property)
            or type(raw).__name__
            in {
                "CachedProperty",
                "AxisProperty",
                "cache_readonly",
                "getset_descriptor",
                "member_descriptor",
                "_tuplegetter",
                "ClassProperty",
                "property",
            }
        )
    ):
        return "property"
    if inspect.isclass(obj):
        if member:
            return "attribute"
        return "exception" if issubclass(obj, BaseException) else "class"
    if inspect.isroutine(obj) or isinstance(raw, (classmethod, staticmethod)):
        return "method" if member else "function"
    return "attribute" if member else "data"


def capture(obj, key):
    with warnings.catch_warnings(record=True) as observed:
        warnings.simplefilter("always")
        result = getattr(obj, key, UNKNOWN)
    return result, sorted({w.category.__name__ for w in observed})


def wheel_modules():
    """Partition installed Python modules before deciding which surfaces to inspect."""
    files = importlib.metadata.files("pandas")
    if not files:
        raise ValueError("Expected a pandas wheel with RECORD metadata")
    for file in sorted(files, key=str):
        if file.parts[0] != "pandas" or file.suffix != ".py":
            continue
        parts = file.with_suffix("").parts
        name = ".".join(parts).removesuffix(".__init__")
        if name in extension_tests.MODULES:
            reason = extension_tests.MODULES[name]
        elif "tests" in parts or file.name == "conftest.py":
            reason = "tests"
        elif any(x in {"core", "compat"} for x in name.split(".")):
            reason = "private namespace"
        elif any(x.startswith("_") for x in name.split(".")):
            reason = "underscored"
        else:
            reason = MODULES.get(name, "visible")
        yield name, str(file), reason


def module_plan():
    plan = MODULES.copy()
    for name, _, policy in wheel_modules():
        if policy == "visible":
            plan[name] = policy
    return plan


def module_walk(plan, *, optional=False):
    """Follow exported module attributes even when a spelling is not importable."""
    pending = [(name, policy, None, ()) for name, policy in plan.items()]
    known = set(plan)
    for name, policy, obj, parents in pending:
        if obj is None:
            try:
                obj = importlib.import_module(name)
            except ImportError as exc:
                if not optional:
                    raise
                yield name, policy, exc
                continue
        yield name, policy, obj
        for leaf in sorted(getattr(obj, "__all__", ())):
            key = name + "." + leaf
            if key in known:
                continue
            value = getattr(obj, leaf)
            if (
                isinstance(value, ModuleType)
                and value.__name__.startswith("pandas.")
                and value not in (*parents, obj)
            ):
                known.add(key)
                pending.append((key, "alias", value, (*parents, obj)))


def module_scope(rule):
    if rule == "visible":
        return "exposed"
    if rule in {"extension tests", "extension fixtures"}:
        return "documented"
    return "public"


def namespaces(c):
    rows, warnings_seen, policy, discovery = [], [], [], []
    plan = module_plan()
    c.csv("release/python-modules.csv", "module file policy", wheel_modules())
    for module, rule, mod in module_walk(plan):
        c.modules[module] = mod
        e = c.add(
            module,
            "module",
            obj=mod,
            module=module,
            kind="module",
            scope=c[module].scope if rule == "alias" else module_scope(rule),
            reference=API if rule != "visible" else "",
        )
        e.module = module
        e.availability = "attribute" if rule == "alias" else "import"
        if rule == "alias":
            e.alias = mod.__name__
        exports = set(getattr(mod, "__all__", ()))
        names = {
            x
            for x in dir(mod)
            if not x.startswith("_") and x not in {"annotations", "TYPE_CHECKING"}
        }
        policy.append((module, rule, mod.__name__, e.availability))
        for leaf in sorted(names | exports | set(HIDDEN.get(module, ()))):
            name = module + "." + leaf
            obj, notices = capture(mod, leaf)
            tags = []
            if leaf in names:
                tags.append("dir")
            if leaf in exports:
                tags.append("export")
            if leaf in HIDDEN.get(module, ()):
                tags.append("lazy")
            if obj is UNKNOWN:
                raise ValueError("Missing export " + name)
            category = kind(obj)
            if rule == "alias" and leaf in exports:
                scope = c[module].scope
            elif name in plan:
                scope = module_scope(plan[name])
            elif (
                module == extension_tests.BASE
                and category == "class"
                or module == extension_tests.FIXTURES
                and hasattr(obj, "_fixture_function_marker")
            ):
                scope = "documented"
            elif "lazy" in tags:
                scope = "compatibility" if notices else "exposed"
            elif (
                rule == "namespace"
                and (module != "pandas" or leaf in exports)
                or rule == "exports"
                and leaf in exports
                or name in c.entries
                and c[name].role
            ):
                scope = "public"
            elif name in {
                "pandas.io.stata.StataReader",
                "pandas.io.stata.StataWriter",
                "pandas.tseries.holiday.USFederalHolidayCalendar",
                "pandas.tseries.holiday.USMemorialDay",
                "pandas.tseries.holiday.USLaborDay",
                "pandas.tseries.holiday.MO",
                "pandas.io.sql.SQLTable",
                "pandas.io.parsers.read_csv",
                "pandas.api.internals.create_dataframe_from_blocks",
            }:
                scope = "documented"
            elif name in {
                "pandas.io.common.IOHandles",
                "pandas.io.pytables.TableIterator",
                "pandas.io.sas.sas7bdat.SAS7BDATReader",
                "pandas.io.sas.sas_xport.XportReader",
            } or (module == "pandas.tseries.holiday" and isinstance(obj, mod.Holiday)):
                scope = "observed"
            elif leaf in exports:
                scope = "exported"
            else:
                scope = "exposed"
            if module == "pandas.api.typing.aliases":
                category = "type alias"
            if category == "module" and name not in plan and leaf not in exports:
                scope = "exposed"
            e = c.add(
                name, " ".join(tags), obj=obj, kind=category, module=module, scope=scope
            )
            if name not in plan:
                e.module = module
                e.availability = "warning" if notices else "attribute"
                if (
                    name
                    in {"pandas.DataFrame.from_csv", "pandas.io.json.json_normalize"}
                    and not e.role
                ):
                    e.scope = "compatibility"
            if rule == "alias":
                e.alias = mod.__name__ + "." + leaf
            if notices:
                warnings_seen.extend((name, x) for x in notices)
            rows.append(
                (
                    module,
                    leaf,
                    category,
                    scope,
                    " ".join(tags),
                    qualified(obj) if category != "module" else obj.__name__,
                )
            )
        for name in sorted(vars(mod)):
            if name not in names | exports:
                discovery.append(
                    (
                        module,
                        name,
                        "private" if name.startswith("_") else "import detail",
                    )
                )
    c.csv(
        "interfaces/modules.csv", "module policy provider access", policy, ordered=True
    )
    c.csv("interfaces/namespaces.csv", "module name kind scope origin provider", rows)
    c.csv("interfaces/exclusions.csv", "module name reason", discovery)
    c.csv("interfaces/warnings.csv", "symbol category", warnings_seen)


def special(leaf):
    return leaf in HOOKS or (
        leaf.startswith("__") and leaf.endswith("__") and leaf[2:-2] in OPERATORS
    )


def declaring(cls, leaf):
    return next((base for base in cls.__mro__ if leaf in vars(base)), None)


def aliases(c):
    groups = defaultdict(list)
    for e in c.entries.values():
        if e.obj is UNKNOWN or e.kind not in {
            "class",
            "exception",
            "method",
            "function",
            "property",
        }:
            continue
        obj = getattr(e.obj, "__func__", e.obj)
        groups[(e.owner, id(obj))].append(e)
    for entries in groups.values():

        def rank(e):
            return (
                SCOPES.index(e.scope),
                bool(e.alias),
                not bool(e.page),
                e.leaf != getattr(e.obj, "__name__", ""),
                len(e.symbol),
                e.symbol,
            )

        first = min(entries, key=rank)
        for e in entries:
            if e is not first and not e.alias:
                e.alias = first.symbol


def member(c, owner, cls, leaf, inst=UNKNOWN):
    symbol = owner.symbol + "." + leaf
    known = symbol in c.entries
    raw = inspect.getattr_static(cls, leaf, UNKNOWN)
    base = declaring(cls, leaf)
    if not known and base is object:
        return
    disabled = leaf == "__hash__" and raw is None
    suite_hook = owner.module == extension_tests.BASE and leaf in extension_tests.HOOKS
    if leaf.startswith("_") and not known and not suite_hook:
        if not special(leaf) or (raw is None and not disabled):
            return
        if base and base.__module__ in {"builtins", "abc", "typing"}:
            return
    if not known and leaf in {"mro", "register"} and base is None:
        return
    value = raw
    via = "descriptor"
    if isinstance(raw, (classmethod, staticmethod)) or type(raw).__name__ == "Accessor":
        value, _ = capture(cls, leaf)
    elif raw is UNKNOWN and inst is not UNKNOWN:
        value = inspect.getattr_static(inst, leaf, UNKNOWN)
        via = "instance"
    if value is UNKNOWN:
        if not known:
            return
        via = "unresolved"
    category = kind(value, True, raw)
    if value is UNKNOWN:
        category = "method" if c[symbol].role == "py:method" else "attribute"
    if symbol in {"pandas.DataFrame.plot", "pandas.Series.plot"}:
        category = "accessor"
    origin = "member" if via == "descriptor" else via
    if via == "unresolved" and known and c[symbol].origins == {"redirect"}:
        category = "declaration"
    if owner.scope in {"compatibility", "exposed", "exported", "observed"}:
        scope = owner.scope
    elif owner.kind == "type alias":
        scope = "protocol"
    elif (
        owner.symbol == "pandas.io.sql.SQLTable"
        or owner.symbol == "pandas.plotting.plot_params"
        and base is dict
    ):
        scope = "observed"
    elif special(leaf) or leaf.startswith("_"):
        scope = "protocol"
    elif known and value is UNKNOWN:
        scope = "compatibility" if c[symbol].origins == {"redirect"} else "documented"
    elif owner.module == extension_tests.BASE:
        scope = "documented"
    elif via == "instance" and not known:
        scope = "observed"
    else:
        scope = "public"
    if category == "accessor" and owner.symbol not in ACCESSORS and not known:
        scope = "exposed"
    e = c.add(
        symbol,
        origin,
        owner=owner.symbol,
        module=owner.module,
        kind=category,
        obj=value,
        parent=cls,
        base_class=qualified(base) if base else "",
        scope=scope,
    )
    e.scope = scope
    e.availability = "disabled" if disabled else via
    provider = owner
    while provider.alias and provider.kind != "accessor":
        provider = c[provider.alias]
    if provider is not owner and provider.symbol + "." + leaf in c.entries:
        other = c[provider.symbol + "." + leaf]
        if other.availability and other.obj is not UNKNOWN and other.public:
            e.alias = other.symbol
            if not e.page and not e.role:
                e.progress = other.progress or other.symbol
    return e


def members(c, samples):
    owners = []
    for e in c.entries.values():
        if e.kind in {"class", "exception", "type alias"} and e.scope != "exposed":
            owners.append(e)
    # For each re-export, inspect the provider before distributing progress.
    owners.sort(key=lambda e: (bool(e.alias), not bool(e.page), e.symbol))
    visited = set()
    while owners:
        owner = owners.pop(0)
        if owner.symbol in visited:
            continue
        visited.add(owner.symbol)
        inst = samples.get(owner.symbol, UNKNOWN)
        cls = owner.obj
        if not inspect.isclass(cls):
            continue
        names = set(dir(cls)) | {
            n.rpartition(".")[2]
            for n in c.entries
            if n.rpartition(".")[0] == owner.symbol
        }
        if inst is not UNKNOWN:
            names.update(
                k
                for k in dir(inst)
                if not k.startswith("_")
                and inspect.getattr_static(inst, k, UNKNOWN) is not UNKNOWN
            )
            names.update(
                k for k in getattr(inst, "__dict__", {}) if not k.startswith("_")
            )
        for leaf in sorted(names):
            e = member(c, owner, cls, leaf, inst)
            if e and e.kind == "accessor" and owner.symbol in ACCESSORS:
                owners.append(e)

    extension_tests.share_inherited(c)
    singletons = []
    for owner in tuple(c.entries.values()):
        if (
            not owner.public
            or owner.owner
            or owner.kind != "data"
            or owner.symbol == "pandas.options"
        ):
            continue
        cls = type(owner.obj)
        provider = qualified(cls)
        if (
            not provider.startswith("pandas.")
            and provider != "dateutil._common.weekday"
        ):
            continue
        names = {leaf for leaf in dir(owner.obj) if not leaf.startswith("_")}
        if provider.startswith("pandas."):
            names.update(
                leaf
                for leaf in dir(cls)
                if special(leaf) and declaring(cls, leaf) is not None
            )
        elif callable(owner.obj):
            names.add("__call__")
        for leaf in sorted(names):
            e = member(c, owner, cls, leaf, owner.obj)
            if e is None:
                continue
            e.origins.add("singleton")
            alias = provider + "." + leaf
            if alias in c.entries and alias != e.symbol:
                e.alias = alias
                e.progress = c[alias].progress or alias
            singletons.append(
                (owner.symbol, provider, leaf, e.symbol, e.progress or e.symbol)
            )
    c.csv(
        "interfaces/singletons.csv", "owner concrete member symbol progress", singletons
    )

    # Catch declarations that have a qualified owner outside the module exports.
    for e in list(c.entries.values()):
        if e.availability:
            continue
        parent = e.symbol.rpartition(".")[0]
        if parent in c.entries and inspect.isclass(c[parent].obj):
            member(c, c[parent], c[parent].obj, e.leaf, samples.get(parent, UNKNOWN))
        else:
            e.availability = "unresolved"
            e.module = c.module_for(e.symbol)
            e.kind = e.kind or e.role.replace("py:", "") or "declaration"
            if e.origins == {"redirect"}:
                e.scope = "compatibility"

    for e in c.entries.values():
        if e.alias and e.alias not in c.entries:
            raise ValueError("Missing alias target " + e.alias)
        if not e.module or not e.kind or not e.scope or not e.availability:
            raise ValueError("Incomplete binding " + e.symbol)
        if not e.progress:
            e.progress = e.symbol
    c.csv(
        "interfaces/unresolved.csv",
        "symbol origin role reference",
        (
            (e.symbol, e.origin, e.role, e.reference)
            for e in c.entries.values()
            if e.availability == "unresolved"
        ),
    )


def sample_members(c, samples):
    instances = []
    rows = []
    for name, instance in sorted(samples.items()):
        e = c[name]
        cls = e.obj
        relation = "instance"
        if not isinstance(instance, cls):
            if e.kind != "accessor":
                raise ValueError((name, type(instance), cls))
            relation = "accessor implementation"
        instances.append(
            (name, qualified(type(instance)), relation, "examples/objects.py")
        )
        for leaf in dir(instance):
            if leaf.startswith("_") and not special(leaf):
                continue
            raw = inspect.getattr_static(instance, leaf, UNKNOWN)
            if raw is UNKNOWN:
                resolution = "dynamic"
            elif leaf in getattr(instance, "__dict__", {}):
                resolution = "instance"
            else:
                resolution = "descriptor"
            symbol = name + "." + leaf
            rows.append((name, leaf, resolution, symbol if symbol in c.entries else ""))
    c.csv("interfaces/instances.csv", "symbol concrete relation example", instances)
    c.csv("interfaces/instance-members.csv", "owner name resolution symbol", rows)


def collect(c):
    namespaces(c)
    aliases(c)
    from examples.objects import instances

    from . import intermediates

    with instances() as samples:
        members(c, samples)
        sample_members(c, samples)
        intermediates.observe(c, samples)
    aliases(c)
