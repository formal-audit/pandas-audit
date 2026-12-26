# Release evidence

[All topics](../README.md) · [Audit guide](../guide.md) · [Interfaces](../interfaces/README.md) · [Examples](../examples/README.md) · [Manifest](index.csv)

The reference profile runs [pandas 3.1.2](https://pypi.org/project/pandas/3.1.2/) with NumPy 2.5.5 and CPython 3.14.10 on Linux x86_64. Source links use [v3.1.2](https://github.com/pandas-dev/pandas/tree/v3.1.2) at [`c00460c`](https://github.com/pandas-dev/pandas/commit/c00460c6f8607524c07f0b506fb232256e1dded2). The [3.1 reference](https://pandas.pydata.org/pandas-docs/version/3.1/reference/index.html) supplies chapter order, declarations and links. The [archive](https://pandas.pydata.org/pandas-docs/version/3.1/pandas.zip) and its Sphinx inventory are pinned by digest. The live documentation URL may advance within the release series.

<a id="public-coverage"></a>

## Public coverage

The [coverage tables](../interfaces/coverage.md) compare discovery evidence with indexed names and their review locations. The [reference introduction](https://pandas.pydata.org/pandas-docs/version/3.1/reference/index.html) identifies the top-level API and public subpackages. It names functions in `pandas.io`, `pandas.tseries` and `pandas.util` selectively and treats `pandas.core` and `pandas.compat` as private. Inspect [module policies](../interfaces/modules.csv) and the [wheel module inventory](python-modules.csv) to see how each path is handled.

| Scope | Entry rule |
| --- | --- |
| `public` | Top-level exports, reference paths, named public subpackages and the public members of their classes and accessors |
| `documented` | Paths identified by manual tables, guides or explicit interfaces of selected modules, including the types used by readers and callbacks |
| `protocol` | Python special methods, documented extension hooks, file-like protocols, deferred column lookups and contracts reached through interchange objects |
| `exported` | Additional explicit `__all__` spellings in selectively documented modules |
| `observed` | Concrete reader types, public-facing instance fields and provider-specific behavior whose availability can depend on construction |
| `compatibility` | Warning-producing spellings and documentation redirects without a binding |
| `exposed` | Other visible module attributes, imports and implementation details outside the public contract |
| `internal` | Compiled specializations, capsule slots and Cython exports |

`--public` includes public, documented, protocol, exported and observed rows. The extra paths help trace a call. Their presence alone does not give them the stability of a documented pandas API. `--all` adds compatibility, exposed and internal rows. Definitions have a separate [source checklist](../implementation/README.md).

### Independent comparisons

- The [manual index](../interfaces/manual.csv) preserves repeated placements. [Inventory rows](../interfaces/inventory.csv) keep original spellings and resolved targets, including private offset paths with public destinations. The release reader checks the corresponding HTML fragments. [Redirects](../interfaces/redirects.csv) record destination status separately.
- [Export lists](../interfaces/exports.csv), [visible module names](../interfaces/namespaces.csv) and [pandas’ API test expectations](api-tests.csv) are independent inputs. The [test source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/api/test_api.py) defines the expected top-level names and toolkit namespaces. The scanner follows exported module attributes recursively. Both `pd.offsets` and `pandas.tseries.api.offsets` expose the members of `pandas.tseries.offsets`. Attribute access and importability are recorded separately.
- [Named objects](../interfaces/singletons.csv) link exported values and observed holiday rules to their concrete types and review locations. For instance, `USLaborDay.dates` uses the `Holiday.dates` review. The [option registry](../interfaces/options.csv) supplies setting paths under `pandas.options`.
- [Extension contracts](../interfaces/extensions.csv) pair optional protocols with examples from concrete arrays and dtypes. [Protocol slots](../interfaces/hooks.csv) include disabled operations. For example, `DataFrame.__hash__` is `None` and `hash(df)` raises `TypeError`.
- The [extension testing guide](https://pandas.pydata.org/pandas-docs/version/3.1/development/extending.html#testing-extension-arrays) directs array authors to [base classes](../modules/pandas.tests.extension.base.md) and [pytest fixtures](../modules/pandas.tests.extension.conftest.md). The [suite table](../interfaces/extension-tests.csv) separates direct parameters, class fixtures and fixtures from `conftest.py`. A required fixture reaches `NotImplementedError` when the consuming test needs a concrete implementation. The [example subclass](../examples/extension_suite.py) exercises the dtype tests.
- The [class walk](../interfaces/class-scan.csv) combines the class directory with names on its bases. [Member resolution](../interfaces/members.csv) distinguishes descriptors, instance fields and protocol methods. The [constructed-object scan](../interfaces/instance-members.csv) records concrete fields and dynamic entries. The [assignment table](../interfaces/assignments.csv) records annotations and writes to named attributes on each class and its bases. A `conditional` entry has a source declaration but was absent from the inspected object. The full wheel check tries inherited `.str` accessors on populated and empty specialized indexes before accepting their exclusion. Parameter choices inherit the scope of the owning interface. User-supplied column names and third-party accessors have open-ended names. Review their [access](../interfaces/indexing.md) and [registration](../reference/extensions.md) contracts.
- The [deferred column map](../interfaces/deferred.csv) pairs each named Series and DataFrame member and accessor with its lookup on a `pandas.col` expression. The wheel check builds these lookups and verifies the binding of `case_when` and the deferred `qcut` call. [Evaluation examples](../examples/checks.py#L394) cover repeated labels, argument evaluation and edits to a column between construction and use.
- [Reader conditions](../interfaces/conditions.csv) distinguish reader objects from iterator elements and mapping values. The wheel check inspects read and selection signatures for streaming parameters. [In-memory samples](../examples/objects.py) supply XPORT records, SAS7BDAT column descriptors and HDF table iterators. [Reader checks](../examples/checks.py#L445) exercise chunk boundaries and stream ownership.
- The [interchange table](../interfaces/interchange.csv) traces column and buffer members to protocol declarations and concrete implementations. The wheel check reads index metadata, null descriptions, categorical fields, dtype tuples, buffer positions and device identifiers on nullable text, categorical and integer columns.
- The [return object scan](../interfaces/intermediates.csv) resolves each observed member to its own checklist or the corresponding subscription or accessor. Compare temporal dtypes, text storage, integer and block sparse indexes, online windows and HDF storage formats. The producer of an object can be public while a concrete provider is internal.
- [verify_public.py](../verify_public.py) walks the installed wheel in a fresh process. It checks public spellings and review destinations against exports, the manual, class and instance members, extension dtypes, options, parser tokens, frequency rules, Excel engines, plot kinds and group operations. The minimal run omits optional object construction, unavailable style modules and the pytest suite.
- The [trial records](../interfaces/trials.csv) describe the inputs actually exercised. A type annotation, an option mentioned in a branch or a parsed spelling need not work in every context. External engine implementations and arbitrary user code lie outside the pandas source map.

### Source and tests

[Source hashes](../implementation/files.csv) cover package Python files and stubs, Cython sources and declarations, expanded template origins, C and C++ files and headers. The implementation checklist includes the extension test classes and fixtures provided for external use. Other test code falls outside the implementation checklist. [Test hashes](test-files.csv) cover the `test_*.py` inputs. The source reader records definition spans for Python and native functions, and declaration lines for Cython. Template-generated names refer back to the defining template. A [location relation](../interfaces/locations.csv) can identify a declaration, binding, provider class or owner when the callable has no distinct source body.

[Caller candidates](../interfaces/references.csv) come from syntax in release functions and tests. An import, inferred receiver, matching test name and matching attribute spelling carry different evidence. The [selected test lead](../interfaces/test-links.csv) can use a related provider, alias or owner. A blank entry means no suitable lead was selected. Inspect the test before drawing conclusions about branch coverage.

### Wheels and profiles

[PyPI artifacts](artifacts.csv) give archive URLs, sizes and SHA-256 digests. The [wheel inventory](wheel-files.csv) compares normalized package filenames and line-ending-normalized text hashes. Native extensions compare by path. Their platform-specific binary contents and runtime behavior can differ. The wheel reader checks the plotting entry point. Only the environments in [profiles.csv](profiles.csv) have runtime observations.

The [baseline](baseline.csv) includes module access, class members, selected options and small behavior probes. [Differences](differences.csv) give a profile’s value against that baseline. The interpreter matrix uses minimal environments. A difference can come from optional dependencies, the interpreter or NumPy. For example, examine `DataFrame.style` in the absence of Jinja2 and inferred text storage in the absence of PyArrow. Process-setting profiles use the full environment.

<a id="reproduce"></a>

## Reproduce

Run from the repository root. The lookup and integrity check need only Python 3.11 or newer. The manifest hashes generated output after normalizing Markdown completion marks. The checks leave the review state untouched.

```sh
python3 audit.py --check
python3 -m unittest discover
```

Use the [pinned environment](../requirements.txt) for regeneration. The commands below assume a fresh scratch directory and the reference Python build.

```sh
work="$HOME/.local/state/agent-scratch/pandas-audit"
mkdir -p "$work/archives" "$work/tmp"
export TMPDIR="$work/tmp" MPLCONFIGDIR="$work/matplotlib" MPLBACKEND=Agg
python3.14 -m venv "$work/reference"
. "$work/reference/bin/activate"
python -m pip install -r requirements.txt
python verify_public.py
python -m pytest -p no:cacheprovider examples/extension_suite.py
python verify_profiles.py
python verify_release.py --artifacts "$work/archives" --download --wheels
python audit.py --verify "$work/archives/pandas.zip"
```

[verify_release.py](../verify_release.py) verifies the source and HTML archive digests before parsing them. `--download` fetches missing inputs. Omit it for offline use. `--wheels` includes the full PyPI wheel comparison. By default the program compares generated content with the repository. `--emit` writes generated files and a manifest into an unused directory for inspection. It refuses to overwrite a working tree.

For the [profile matrix](../verify_profiles.py), use `matrix/<profile>/bin/python` under the scratch directory for each minimal interpreter named in [profiles.csv](profiles.csv). Use the recorded Python and NumPy versions, pandas 3.1.2, python-dateutil 4.0.0 and tzdata 2026.6. A trailing `t` denotes a free-threaded build.

```sh
python verify_profiles.py --matrix "$work/matrix"
python verify_profiles.py --profile cp314 --python "$work/matrix/cp314/bin/python"
"$work/matrix/cp314/bin/python" verify_public.py --minimal
```
