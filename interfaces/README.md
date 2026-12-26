# Interface index

[All topics](../README.md) · [Audit guide](../guide.md) · [Public coverage](coverage.md) · [Objects](../objects/README.md) · [Modules](../modules/README.md) · [Release evidence](../release/README.md)

Look up a public spelling in [api.csv](../api.csv). Use [targets.csv](targets.csv) for an argument value, return field, option, special syntax or dispatch branch. The `page` and `anchor` columns locate its review. A `progress` value different from the spelling identifies a shared checkbox.

## Behavior checklists

| Area | Checklists | Evidence |
| --- | --- | --- |
| Arguments | [Parameter choices by topic](modes/README.md) · [Callbacks](callbacks.md) | [Values and origins](choices.csv), [literal types](literals.csv), [branch comparisons](comparisons.csv), [callable parameters](callbacks.csv) |
| Outputs | [Return fields and dependent forms](results.md) · [Intermediate objects](intermediates.md) | [Input variants and providers](intermediates.csv), [returns and yields](returns.csv), [result declarations](result-types.csv), [tuple fields](results.csv), [conditions](conditions.csv), [producers](producers.csv) |
| Selection | [Reading, assigning and deleting](indexing.md) · [Index objects](../reference/indexing.md) | [Declared and inherited members](members.csv), [instance attributes](instance-members.csv) |
| Expressions | [Operators, functions and names](expressions.md) · [DataFrame evaluation](../reference/frame.md#dataframe-eval) · [Deferred columns](deferred.md) | [Parser and engine trials](expressions.csv), [fixed inputs](../examples/expressions.py), [expression receivers and providers](deferred.csv) |
| Grouping and windows | [String dispatch](groupby.md) · [Compiled methods](../kernels/dispatch.md) | [GroupBy registries](groupby.csv), [dispatch sites](../kernels/dispatch.csv) |
| Data representation | [Dtype spellings](dtypes.md) · [Frequency rules](frequencies.md) | [Dtype providers](dtypes.csv), [parser results](frequencies.csv) |
| Files | [Readers and writers](../reference/io.md) · [Input options](modes/io.md) · [Suffixes](compression.md) · [Missing tokens](missing.md) | [Excel engines](engines.csv), [compression mapping](compression.csv), [CSV trials](missing.csv), [selector trials](trials.csv) |
| Streaming and callbacks | [SAS formats](results.md#section-pandas-read-sas) · [File handles](../objects/io.common/IOHandles.md) · [HDF iterators](../objects/io.pytables/TableIterator.md) · [SQL callback objects](intermediates.md#section-pandas-io-sql-sqltable-pd-sql) | [Reader selection](conditions.csv), [metadata fields](results.csv), [concrete providers](intermediates.csv) |
| Settings | [Option hierarchy](options.md) · [Environment, build and entry points](environment.md) | [Defaults and validators](options.csv), [future settings](future.csv), [environment reads](environment.csv), [profile differences](../release/differences.csv) |
| Extensions | [Extension types](../reference/extensions.md) · [Optional hooks](extensions.md) · [Column and buffer protocol](interchange.md) | [Hook providers](extensions.csv), [protocol methods by owner](hooks.csv), [interchange implementations](interchange.csv), [typing aliases](../reference/aliases.md) |
| Extension testing | [Test suites](../modules/pandas.tests.extension.base.md) · [Fixture contracts](../modules/pandas.tests.extension.conftest.md) | [Inherited methods, parameters and fixtures](extension-tests.csv), [nullable integer example](../examples/extension_suite.py) |
| Display | [Styles](../reference/style.md) · [Plot options and grouped plots](plotting.md) · [Plot methods](../objects/pandas/DataFrame.plot.md) | [Plot dispatch](plotting.csv), [entry points](environment.md) |
| Native code | [Kernel signatures](../kernels/loops.md) · [C slots](../native/capsules.md) · [Cython exports](../native/cython.md) | [Native index](../native/README.md), [source declarations](../implementation/README.md) |

A literal can come from a shared annotation, an overload, an option list, a boolean default or a runtime registry. Inspect the evidence and the surrounding branch. The [trials](trials.csv) give the selected arguments, companion conditions and observed outcome. A missing dependency, a rejected combination and an unsupported spelling require different conclusions.

## Find the provider

| Question | Where to look |
| --- | --- |
| Where is this path documented? | [Reference tables](manual.csv), [inventory targets](inventory.csv), [class tables](class-tables.csv), [manual examples](examples.csv), [guide links](guides.csv) |
| Which names were visible? | [Module policies](modules.csv), [exports](exports.csv), [namespace bindings](namespaces.csv), [other module attributes](exclusions.csv), [API test expectations](../release/api-tests.csv) |
| Which object supplies the member? | [Class scan](class-scan.csv), [member resolution](members.csv), [members of named objects](singletons.csv), [constructed instances](instances.csv), [instance scan](instance-members.csv), [field assignments](assignments.csv), [aliases](aliases.csv) |
| What does a call accept? | [Signatures](calls.csv), [positions and defaults](positions.csv), [manual parameters](parameters.csv), [runtime documentation](docstrings.csv), [forwarded arguments](forwarded.csv), [overloads](overloads.csv), [opaque signatures](opaque.csv) |
| What is declared or returned? | [Field declarations](fields.csv), [data and type aliases](values.csv), [errors and warnings](exceptions.csv), [local fixtures](../examples/cases.csv) |
| How do I trace this path? | [Source relations](locations.csv), [definition pages](../implementation/public.csv), [test leads](test-links.csv), [caller candidates](references.csv) |
| What if a spelling does not resolve? | [Manual redirects](redirects.csv), [unresolved paths](unresolved.csv), [lookup warnings](warnings.csv), [manual notices](deprecations.csv) |

For an alias, follow the shared review to the declaring class. For example, [`pandas.tseries.api.offsets.MonthEnd.rollforward`](../objects/tseries.api.offsets/MonthEnd.md#section-methods) leads to [`MonthEnd.rollforward`](../objects/tseries.offsets/MonthEnd.md#tseries-offsets-monthend-rollforward). [`USLaborDay.dates`](../objects/tseries.holiday/USLaborDay.md#section-methods) uses the [`Holiday.dates`](../reference/offset_frequency.md#tseries-holiday-holiday-dates) review.

The [module map](../modules/README.md) separates documented paths from other visible imports. [`DataFrame.from_csv`](../objects/pandas/DataFrame.md#dataframe-from-csv) and [`pandas.io.json.json_normalize`](../modules/pandas.io.json.md#io-json-json-normalize) are redirects without a live binding on this release. Follow their destinations for the current call.
