# pandas 3.1.2 audit

[Audit guide](guide.md) · [Public coverage](interfaces/coverage.md) · [Interface index](interfaces/README.md) · [Objects and accessors](objects/README.md) · [Modules](modules/README.md) · [Source definitions](implementation/README.md) · [Release evidence](release/README.md)

Start with a topic or look up a call below. Each checkbox leads to the manual or implementation. Follow its links for the object’s members, argument choices, return fields and tests. The [worked merge example](guide.md#example-record) shows how to record a review.

The map follows the [pandas 3.1 reference](https://pandas.pydata.org/pandas-docs/version/3.1/reference/index.html) and uses the [3.1.2 release](https://pypi.org/project/pandas/3.1.2/) for code and behavior. The [coverage checks](release/README.md#public-coverage) compare the manual with the wheel, pandas’ API tests, live objects and runtime registries. Mark a checkbox only when the [audit record](guide.md#audit-record) supports a conclusion for that scope.

## Topics in reference order

| Topic | What to check |
| --- | --- |
| [Input and output](reference/io.md) | [CSV parsing](reference/io.md#read-csv), [missing tokens](interfaces/missing.md), [compression](interfaces/compression.md), [SAS readers](interfaces/results.md#section-pandas-read-sas), spreadsheets, databases and columnar formats |
| [General functions](reference/general_functions.md) | [Merges](reference/general_functions.md#merge), [deferred columns](interfaces/deferred.md), concatenation, reshaping, binning, conversions and hashing |
| [Series](reference/series.md) | Alignment, arithmetic, statistics, [string methods](objects/pandas/Series.str.md), categorical, temporal and nested data |
| [DataFrame](reference/frame.md) | Construction, [selection and assignment](interfaces/indexing.md), reduction, reshaping, copying and serialization |
| [Arrays, scalars and data types](reference/arrays.md) | [Dtype spellings](interfaces/dtypes.md), masks, storage, precision, [timestamps](reference/arrays.md#timestamp) and interval bounds |
| [Index objects](reference/indexing.md) | Match positions, slices, duplicates, level codes and specialized indexes |
| [Date offsets, frequencies and holidays](reference/offset_frequency.md) | Calendar arithmetic, business sessions and [period versus offset parsing](interfaces/frequencies.md) |
| [Window](reference/window.md) | Rolling, expanding, weighted and exponentially weighted operations, custom bounds and [kernel dispatch](kernels/dispatch.md) |
| [GroupBy](reference/groupby.md) | Partitions, [named operations](interfaces/groupby.md), reductions, transforms, filters and [callbacks](interfaces/callbacks.md) |
| [Resampling](reference/resampling.md) | Bin membership, labels, timezone transitions, fill rules and [aggregation](objects/api.typing/Resampler.md) |
| [Style](reference/style.md) | Formatters, labels, subsets, templates and rendered tables |
| [Plotting](reference/plotting.md) | Accessors, [grouped plots](interfaces/plotting.md), converters and backend selection |
| [Options and settings](reference/options.md) | [Registered keys](interfaces/options.md), defaults, temporary overrides and [process settings](interfaces/environment.md) |
| [Extensions](reference/extensions.md) | Dtypes, arrays, indexers, accessors, [optional hooks](interfaces/extensions.md) and [interchange buffers](interfaces/interchange.md) |
| [Testing](reference/testing.md) | Equality criteria, diagnostics, warnings, exceptions and [extension test suites](modules/pandas.tests.extension.base.md) |
| [Missing values](reference/missing_value.md) | Scalar behavior, [nullable logic](objects/api.typing/NAType.md) and [missing timestamps](objects/api.typing/NaTType.md) |
| [Typing aliases](reference/aliases.md) | Accepted literals, file-like protocols and data-dependent input types |

## Find a review

The lookup uses the Python standard library and runs offline. Run `python3 audit.py` for the next open callable. Use `python3 audit.py --public --names` to list every indexed public name and contract, including data, modules and protocols. The [top-level module](modules/pandas.md) and [object index](objects/README.md) include names outside the reference tables.

```sh
python3 audit.py --topic reference/groupby --kind method
python3 audit.py --next pd.read_csv
python3 audit.py --public --parameter dtype_backend --names --limit 12
python3 audit.py 'df.loc[mask, "v"] = values'
python3 audit.py --signature 'df.groupby("k")["v"].sum()'
python3 audit.py --choices pd.merge --parameter validate
python3 audit.py 'pd.cut(values, 3, retbins=True)[1]'
python3 audit.py --members Series.str
python3 audit.py 'pd.col("name").str.title()'
python3 audit.py --members 'pd.read_sas("items.xpt", iterator=True)'
python3 audit.py --protocols pd.api.extensions.ExtensionArray
python3 audit.py --tests pandas.tests.extension.base.BaseDtypeTests.test_name
python3 audit.py 's.ewm(alpha=0.5).online().mean(update=batch)'
python3 audit.py --trials Series.interpolate
python3 audit.py --loops 's.rolling(3).mean()'
python3 audit.py --tests DataFrame.merge --limit 5
python3 audit.py --check
```

Use [api.csv](api.csv) for qualified names and [targets.csv](interfaces/targets.csv) for behavior and call forms. Each row points to a page and an anchor. The [examples](examples/README.md) give small inputs and independent checks. The [kernel index](kernels/README.md) and [native interfaces](native/README.md) connect Python calls to their implementations.
