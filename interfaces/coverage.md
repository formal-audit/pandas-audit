# Public interface coverage

[All topics](../README.md) · [Interface index](README.md) · [Scope rules](../release/README.md#public-coverage) · [Reproduce](../release/README.md#reproduce)

Use these tables to trace a name from its discovery source to a review. The columns come from the release evidence and the Markdown locations in [api.csv](../api.csv) and [targets.csv](targets.csv). A destination means that a review is available. Its checkbox records the decision.

[Discovery sources](#sources) · [Reference topics](#reference) · [Namespaces](#namespaces) · [Classes and accessors](#objects)

<a id="sources"></a>

## Discovery sources

Each row uses distinct spellings within that source. Indexed names include related nonpublic paths. Public means the path is included by `--public`. Reviews are distinct checkbox locations across the indexed names. Repeated manual placements and re-exports can share locations.

| Evidence | Discovered | Indexed | Public | Reviews |
| --- | ---: | ---: | ---: | ---: |
| [Sphinx Python objects](inventory.csv) | 1754 | 1754 | 1754 | 1754 |
| [Reference tables](manual.csv) | 1683 | 1683 | 1683 | 1683 |
| [Class tables](class-tables.csv) | 1017 | 1017 | 1017 | 1017 |
| [API test expectations](../release/api-tests.csv) | 284 | 284 | 284 | 284 |
| [Explicit exports](exports.csv) | 487 | 487 | 487 | 487 |
| [Class directories and bases](class-scan.csv) | 5737 | 5737 | 5731 | 4450 |
| [Concrete fields and members](instance-members.csv) | 4493 | 4493 | 4493 | 4363 |
| [Field assignments and annotations](assignments.csv) | 440 | 440 | 440 | 391 |
| [Protocol hooks](hooks.csv) | 2720 | 2720 | 2720 | 2720 |
| [Intermediate results](intermediates.csv) | 510 | 510 | 510 | 510 |
| [Interchange objects](interchange.csv) | 22 | 22 | 22 | 22 |
| [Settings](options.csv) | 75 | 75 | 75 | 75 |
| [Dtype spellings](dtypes.csv) | 29 | 29 | 29 | 29 |
| [Frequency forms](frequencies.csv) | 420 | 420 | 420 | 420 |
| [Expression forms](expressions.csv) | 67 | 67 | 67 | 67 |
| [CSV missing tokens](missing.csv) | 19 | 19 | 19 | 19 |
| [Parameter choices](choices.csv) | 9806 | 9806 | 8564 | 9806 |

The Sphinx row uses resolved targets. The class scan includes inherited accessors that can reject the receiver. The instance row covers named nonprivate attributes with a static binding. Data labels and user registrations use the [selection](indexing.md) and [extension](../reference/extensions.md) contracts. The choice row uses explicit review targets. Blank choice links mark a nullable annotation without another finite alternative.

<a id="reference"></a>

## Reference topics

| Topic | Table placements | Distinct names | Indexed | Reviews |
| --- | ---: | ---: | ---: | ---: |
| [Input/output](../reference/io.md) | 71 | 71 | 71 | 71 |
| [General functions](../reference/general_functions.md) | 36 | 36 | 36 | 36 |
| [Series](../reference/series.md) | 346 | 343 | 343 | 343 |
| [DataFrame](../reference/frame.md) | 218 | 218 | 218 | 218 |
| [pandas arrays, scalars, and data types](../reference/arrays.md) | 227 | 227 | 227 | 227 |
| [Index objects](../reference/indexing.md) | 252 | 252 | 252 | 252 |
| [Date offsets](../reference/offset_frequency.md) | 124 | 124 | 124 | 124 |
| [Frequencies](../reference/offset_frequency.md) | 1 | 1 | 1 | 1 |
| [Holiday calendars](../reference/offset_frequency.md) | 21 | 21 | 21 | 21 |
| [Window](../reference/window.md) | 55 | 55 | 55 | 55 |
| [GroupBy](../reference/groupby.md) | 127 | 127 | 127 | 127 |
| [Resampling](../reference/resampling.md) | 29 | 29 | 29 | 29 |
| [Style](../reference/style.md) | 45 | 45 | 45 | 45 |
| [Plotting](../reference/plotting.md) | 12 | 12 | 12 | 12 |
| [Options and settings](../reference/options.md) | 6 | 6 | 6 | 6 |
| [Extensions](../reference/extensions.md) | 8 | 8 | 8 | 8 |
| [Testing](../reference/testing.md) | 52 | 52 | 52 | 52 |
| [Missing values](../reference/missing_value.md) | 2 | 2 | 2 | 2 |
| [pandas typing aliases](../reference/aliases.md) | 70 | 70 | 70 | 70 |

<a id="namespaces"></a>

## Namespaces

Visible combines the [namespace walk](namespaces.csv), declared exports and selected lazy spellings. The declared column uses `__all__`. A module can hold imports that pandas does not designate as public.

| Module | Visible | Declared | Indexed | Public |
| --- | ---: | ---: | ---: | ---: |
| [`pandas`](../modules/pandas.md) | 121 | 117 | 121 | 118 |
| [`pandas.api`](../modules/pandas.api.md) | 7 | 7 | 7 | 7 |
| [`pandas.api.executors`](../modules/pandas.api.executors.md) | 1 | 1 | 1 | 1 |
| [`pandas.api.extensions`](../modules/pandas.api.extensions.md) | 9 | 9 | 9 | 9 |
| [`pandas.api.indexers`](../modules/pandas.api.indexers.md) | 4 | 4 | 4 | 4 |
| [`pandas.api.interchange`](../modules/pandas.api.interchange.md) | 2 | 2 | 2 | 2 |
| [`pandas.api.internals`](../modules/pandas.api.internals.md) | 5 | 0 | 5 | 1 |
| [`pandas.api.types`](../modules/pandas.api.types.md) | 45 | 6 | 45 | 45 |
| [`pandas.api.typing`](../modules/pandas.api.typing.md) | 28 | 22 | 28 | 22 |
| [`pandas.api.typing.aliases`](../modules/pandas.api.typing.aliases.md) | 70 | 70 | 70 | 70 |
| [`pandas.arrays`](../modules/pandas.arrays.md) | 13 | 13 | 13 | 13 |
| [`pandas.errors`](../modules/pandas.errors.md) | 49 | 46 | 49 | 46 |
| [`pandas.errors.cow`](../modules/pandas.errors.cow.md) | 0 | 0 | 0 | 0 |
| [`pandas.io`](../modules/pandas.io.md) | 19 | 0 | 19 | 9 |
| [`pandas.io.api`](../modules/pandas.io.api.md) | 24 | 24 | 24 | 24 |
| [`pandas.io.clipboard`](../modules/pandas.io.clipboard.md) | 44 | 6 | 44 | 6 |
| [`pandas.io.clipboards`](../modules/pandas.io.clipboards.md) | 11 | 0 | 11 | 0 |
| [`pandas.io.common`](../modules/pandas.io.common.md) | 65 | 0 | 65 | 0 |
| [`pandas.io.excel`](../modules/pandas.io.excel.md) | 4 | 3 | 4 | 3 |
| [`pandas.io.feather_format`](../modules/pandas.io.feather_format.md) | 12 | 0 | 12 | 0 |
| [`pandas.io.formats`](../modules/pandas.io.formats.md) | 4 | 0 | 4 | 0 |
| [`pandas.io.formats.console`](../modules/pandas.io.formats.console.md) | 4 | 0 | 4 | 0 |
| [`pandas.io.formats.css`](../modules/pandas.io.formats.css.md) | 5 | 0 | 5 | 0 |
| [`pandas.io.formats.csvs`](../modules/pandas.io.formats.csvs.md) | 19 | 0 | 19 | 0 |
| [`pandas.io.formats.excel`](../modules/pandas.io.formats.excel.md) | 26 | 0 | 26 | 0 |
| [`pandas.io.formats.format`](../modules/pandas.io.formats.format.md) | 75 | 0 | 75 | 0 |
| [`pandas.io.formats.html`](../modules/pandas.io.formats.html.md) | 15 | 0 | 15 | 0 |
| [`pandas.io.formats.info`](../modules/pandas.io.formats.info.md) | 10 | 0 | 10 | 0 |
| [`pandas.io.formats.printing`](../modules/pandas.io.formats.printing.md) | 27 | 0 | 27 | 0 |
| [`pandas.io.formats.string`](../modules/pandas.io.formats.string.md) | 4 | 0 | 4 | 0 |
| [`pandas.io.formats.style`](../modules/pandas.io.formats.style.md) | 28 | 0 | 28 | 1 |
| [`pandas.io.formats.style_render`](../modules/pandas.io.formats.style_render.md) | 43 | 0 | 43 | 0 |
| [`pandas.io.formats.xml`](../modules/pandas.io.formats.xml.md) | 14 | 0 | 14 | 0 |
| [`pandas.io.html`](../modules/pandas.io.html.md) | 24 | 0 | 24 | 0 |
| [`pandas.io.iceberg`](../modules/pandas.io.iceberg.md) | 8 | 0 | 8 | 0 |
| [`pandas.io.json`](../modules/pandas.io.json.md) | 5 | 5 | 5 | 5 |
| [`pandas.io.orc`](../modules/pandas.io.orc.md) | 14 | 0 | 14 | 0 |
| [`pandas.io.parquet`](../modules/pandas.io.parquet.md) | 31 | 0 | 31 | 0 |
| [`pandas.io.parsers`](../modules/pandas.io.parsers.md) | 10 | 5 | 10 | 6 |
| [`pandas.io.parsers.arrow_parser_wrapper`](../modules/pandas.io.parsers.arrow_parser_wrapper.md) | 21 | 0 | 21 | 0 |
| [`pandas.io.parsers.base_parser`](../modules/pandas.io.parsers.base_parser.md) | 51 | 0 | 51 | 0 |
| [`pandas.io.parsers.c_parser_wrapper`](../modules/pandas.io.parsers.c_parser_wrapper.md) | 27 | 0 | 27 | 0 |
| [`pandas.io.parsers.python_parser`](../modules/pandas.io.parsers.python_parser.md) | 42 | 0 | 42 | 0 |
| [`pandas.io.parsers.readers`](../modules/pandas.io.parsers.readers.md) | 70 | 0 | 70 | 1 |
| [`pandas.io.pickle`](../modules/pandas.io.pickle.md) | 8 | 0 | 8 | 0 |
| [`pandas.io.pytables`](../modules/pandas.io.pytables.md) | 102 | 0 | 102 | 0 |
| [`pandas.io.sas`](../modules/pandas.io.sas.md) | 2 | 1 | 2 | 1 |
| [`pandas.io.sas.sas7bdat`](../modules/pandas.io.sas.sas7bdat.md) | 30 | 0 | 30 | 1 |
| [`pandas.io.sas.sas_constants`](../modules/pandas.io.sas.sas_constants.md) | 105 | 0 | 105 | 0 |
| [`pandas.io.sas.sas_xport`](../modules/pandas.io.sas.sas_xport.md) | 11 | 0 | 11 | 1 |
| [`pandas.io.sas.sasreader`](../modules/pandas.io.sas.sasreader.md) | 10 | 0 | 10 | 0 |
| [`pandas.io.spss`](../modules/pandas.io.spss.md) | 8 | 0 | 8 | 0 |
| [`pandas.io.sql`](../modules/pandas.io.sql.md) | 62 | 0 | 62 | 1 |
| [`pandas.io.stata`](../modules/pandas.io.stata.md) | 57 | 0 | 57 | 2 |
| [`pandas.io.xml`](../modules/pandas.io.xml.md) | 20 | 0 | 20 | 0 |
| [`pandas.offsets`](../modules/pandas.offsets.md) | 46 | 46 | 46 | 46 |
| [`pandas.plotting`](../modules/pandas.plotting.md) | 17 | 17 | 17 | 17 |
| [`pandas.testing`](../modules/pandas.testing.md) | 4 | 4 | 4 | 4 |
| [`pandas.tseries`](../modules/pandas.tseries.md) | 3 | 0 | 3 | 3 |
| [`pandas.tseries.api`](../modules/pandas.tseries.api.md) | 3 | 3 | 3 | 3 |
| [`pandas.tseries.frequencies`](../modules/pandas.tseries.frequencies.md) | 35 | 6 | 35 | 6 |
| [`pandas.tseries.holiday`](../modules/pandas.tseries.holiday.md) | 49 | 20 | 49 | 25 |
| [`pandas.tseries.offsets`](../modules/pandas.tseries.offsets.md) | 46 | 46 | 46 | 46 |
| [`pandas.util`](../modules/pandas.util.md) | 6 | 0 | 6 | 3 |
| [`pandas.util.version`](../modules/pandas.util.version.md) | 20 | 4 | 20 | 4 |

<a id="objects"></a>

## Classes and accessors

The directory column combines nonprivate class and base names. The public column includes inherited methods, properties, protocol hooks, instance fields and [conditional fields](assignments.csv). The reviews column uses the public member locations for that owner.

| Owner | Directory | Indexed from directory | Public members | Reviews |
| --- | ---: | ---: | ---: | ---: |
| [`pandas.ArrowDtype`](../objects/pandas/ArrowDtype.md) | 13 | 13 | 24 | 24 |
| [`pandas.BooleanDtype`](../objects/pandas/BooleanDtype.md) | 14 | 14 | 24 | 24 |
| [`pandas.Categorical`](../objects/pandas/Categorical.md) | 61 | 61 | 96 | 96 |
| [`pandas.CategoricalDtype`](../objects/pandas/CategoricalDtype.md) | 24 | 24 | 35 | 35 |
| [`pandas.CategoricalIndex`](../objects/pandas/CategoricalIndex.md) | 103 | 103 | 154 | 154 |
| [`pandas.CategoricalIndex.str`](../objects/pandas/CategoricalIndex.str.md) | 57 | 57 | 60 | 60 |
| [`pandas.DataFrame`](../objects/pandas/DataFrame.md) | 204 | 204 | 282 | 282 |
| [`pandas.DataFrame.plot`](../objects/pandas/DataFrame.plot.md) | 11 | 11 | 16 | 16 |
| [`pandas.DataFrame.sparse`](../objects/pandas/DataFrame.sparse.md) | 4 | 4 | 4 | 4 |
| [`pandas.DateOffset`](../objects/pandas/DateOffset.md) | 18 | 18 | 38 | 38 |
| [`pandas.DatetimeIndex`](../objects/pandas/DatetimeIndex.md) | 145 | 145 | 197 | 197 |
| [`pandas.DatetimeTZDtype`](../objects/pandas/DatetimeTZDtype.md) | 21 | 21 | 33 | 33 |
| [`pandas.ExcelFile`](../objects/pandas/ExcelFile.md) | 9 | 9 | 14 | 14 |
| [`pandas.ExcelWriter`](../objects/pandas/ExcelWriter.md) | 9 | 9 | 12 | 12 |
| [`pandas.Flags`](../objects/pandas/Flags.md) | 1 | 1 | 5 | 5 |
| [`pandas.Float32Dtype`](../objects/pandas/Float32Dtype.md) | 16 | 16 | 26 | 26 |
| [`pandas.Float64Dtype`](../objects/pandas/Float64Dtype.md) | 16 | 16 | 26 | 26 |
| [`pandas.Grouper`](../objects/pandas/Grouper.md) | 0 | 0 | 7 | 7 |
| [`pandas.HDFStore`](../objects/pandas/HDFStore.md) | 24 | 24 | 35 | 35 |
| [`pandas.Index`](../objects/pandas/Index.md) | 92 | 92 | 143 | 143 |
| [`pandas.Index.str`](../objects/pandas/Index.str.md) | 57 | 57 | 60 | 60 |
| [`pandas.IndexSlice`](../objects/pandas/IndexSlice.md) | 0 | 0 | 1 | 1 |
| [`pandas.Int16Dtype`](../objects/pandas/Int16Dtype.md) | 16 | 16 | 26 | 26 |
| [`pandas.Int32Dtype`](../objects/pandas/Int32Dtype.md) | 16 | 16 | 26 | 26 |
| [`pandas.Int64Dtype`](../objects/pandas/Int64Dtype.md) | 16 | 16 | 26 | 26 |
| [`pandas.Int8Dtype`](../objects/pandas/Int8Dtype.md) | 16 | 16 | 26 | 26 |
| [`pandas.Interval`](../objects/pandas/Interval.md) | 11 | 11 | 34 | 34 |
| [`pandas.IntervalDtype`](../objects/pandas/IntervalDtype.md) | 21 | 21 | 33 | 33 |
| [`pandas.IntervalIndex`](../objects/pandas/IntervalIndex.md) | 111 | 111 | 161 | 161 |
| [`pandas.MultiIndex`](../objects/pandas/MultiIndex.md) | 109 | 109 | 161 | 161 |
| [`pandas.NA`](../objects/pandas/NA.md) | 0 | 0 | 42 | 42 |
| [`pandas.NaT`](../objects/pandas/NaT.md) | 0 | 0 | 104 | 104 |
| [`pandas.NamedAgg`](../objects/pandas/NamedAgg.md) | 1 | 1 | 9 | 9 |
| [`pandas.NamedFunc`](../objects/pandas/NamedFunc.md) | 1 | 1 | 9 | 9 |
| [`pandas.Period`](../objects/pandas/Period.md) | 27 | 27 | 44 | 44 |
| [`pandas.PeriodDtype`](../objects/pandas/PeriodDtype.md) | 20 | 20 | 37 | 37 |
| [`pandas.PeriodIndex`](../objects/pandas/PeriodIndex.md) | 123 | 123 | 173 | 173 |
| [`pandas.RangeIndex`](../objects/pandas/RangeIndex.md) | 96 | 96 | 146 | 146 |
| [`pandas.Series`](../objects/pandas/Series.md) | 203 | 203 | 279 | 279 |
| [`pandas.Series.cat`](../objects/pandas/Series.cat.md) | 11 | 11 | 16 | 16 |
| [`pandas.Series.dt`](../objects/pandas/Series.dt.md) | 56 | 56 | 63 | 63 |
| [`pandas.Series.list`](../objects/pandas/Series.list.md) | 2 | 2 | 4 | 4 |
| [`pandas.Series.plot`](../objects/pandas/Series.plot.md) | 11 | 11 | 16 | 16 |
| [`pandas.Series.sparse`](../objects/pandas/Series.sparse.md) | 7 | 7 | 7 | 7 |
| [`pandas.Series.str`](../objects/pandas/Series.str.md) | 57 | 57 | 60 | 60 |
| [`pandas.Series.struct`](../objects/pandas/Series.struct.md) | 3 | 3 | 3 | 3 |
| [`pandas.SparseDtype`](../objects/pandas/SparseDtype.md) | 13 | 13 | 22 | 22 |
| [`pandas.StringDtype`](../objects/pandas/StringDtype.md) | 11 | 11 | 23 | 23 |
| [`pandas.Timedelta`](../objects/pandas/Timedelta.md) | 22 | 22 | 52 | 52 |
| [`pandas.TimedeltaIndex`](../objects/pandas/TimedeltaIndex.md) | 112 | 112 | 164 | 164 |
| [`pandas.Timestamp`](../objects/pandas/Timestamp.md) | 75 | 75 | 94 | 94 |
| [`pandas.UInt16Dtype`](../objects/pandas/UInt16Dtype.md) | 16 | 16 | 26 | 26 |
| [`pandas.UInt32Dtype`](../objects/pandas/UInt32Dtype.md) | 16 | 16 | 26 | 26 |
| [`pandas.UInt64Dtype`](../objects/pandas/UInt64Dtype.md) | 16 | 16 | 26 | 26 |
| [`pandas.UInt8Dtype`](../objects/pandas/UInt8Dtype.md) | 16 | 16 | 26 | 26 |
| [`pandas.api.executors.BaseExecutionEngine`](../objects/api.executors/BaseExecutionEngine.md) | 2 | 2 | 2 | 2 |
| [`pandas.api.extensions.ExtensionArray`](../objects/api.extensions/ExtensionArray.md) | 37 | 37 | 61 | 61 |
| [`pandas.api.extensions.ExtensionDtype`](../objects/api.extensions/ExtensionDtype.md) | 10 | 10 | 18 | 18 |
| [`pandas.api.extensions.ExtensionScalarOpsMixin`](../objects/api.extensions/ExtensionScalarOpsMixin.md) | 0 | 0 | 2 | 2 |
| [`pandas.api.indexers.BaseIndexer`](../objects/api.indexers/BaseIndexer.md) | 1 | 1 | 3 | 3 |
| [`pandas.api.indexers.FixedForwardWindowIndexer`](../objects/api.indexers/FixedForwardWindowIndexer.md) | 1 | 1 | 3 | 3 |
| [`pandas.api.indexers.VariableOffsetWindowIndexer`](../objects/api.indexers/VariableOffsetWindowIndexer.md) | 1 | 1 | 5 | 5 |
| [`pandas.api.interchange.DataFrame`](../objects/api.interchange/DataFrame.md) | 12 | 12 | 13 | 13 |
| [`pandas.api.types.CategoricalDtype`](../objects/api.types/CategoricalDtype.md) | 24 | 24 | 35 | 35 |
| [`pandas.api.types.DatetimeTZDtype`](../objects/api.types/DatetimeTZDtype.md) | 21 | 21 | 33 | 33 |
| [`pandas.api.types.IntervalDtype`](../objects/api.types/IntervalDtype.md) | 21 | 21 | 33 | 33 |
| [`pandas.api.types.PeriodDtype`](../objects/api.types/PeriodDtype.md) | 20 | 20 | 37 | 37 |
| [`pandas.api.typing.DataFrameGroupBy`](../objects/api.typing/DataFrameGroupBy.md) | 64 | 64 | 81 | 81 |
| [`pandas.api.typing.DatetimeIndexResamplerGroupBy`](../objects/api.typing/DatetimeIndexResamplerGroupBy.md) | 34 | 34 | 58 | 58 |
| [`pandas.api.typing.Expanding`](../objects/api.typing/Expanding.md) | 24 | 24 | 39 | 39 |
| [`pandas.api.typing.ExpandingGroupBy`](../objects/api.typing/ExpandingGroupBy.md) | 24 | 24 | 39 | 39 |
| [`pandas.api.typing.ExponentialMovingWindow`](../objects/api.typing/ExponentialMovingWindow.md) | 11 | 11 | 33 | 33 |
| [`pandas.api.typing.ExponentialMovingWindowGroupBy`](../objects/api.typing/ExponentialMovingWindowGroupBy.md) | 11 | 11 | 33 | 33 |
| [`pandas.api.typing.Expression`](../objects/api.typing/Expression.md) | 1 | 1 | 42 | 42 |
| [`pandas.api.typing.FrozenList`](../objects/api.typing/FrozenList.md) | 13 | 13 | 32 | 32 |
| [`pandas.api.typing.JsonReader`](../objects/api.typing/JsonReader.md) | 2 | 2 | 26 | 26 |
| [`pandas.api.typing.NAType`](../objects/api.typing/NAType.md) | 0 | 0 | 42 | 42 |
| [`pandas.api.typing.NaTType`](../objects/api.typing/NaTType.md) | 78 | 78 | 104 | 104 |
| [`pandas.api.typing.PeriodIndexResamplerGroupBy`](../objects/api.typing/PeriodIndexResamplerGroupBy.md) | 34 | 34 | 58 | 58 |
| [`pandas.api.typing.Resampler`](../objects/api.typing/Resampler.md) | 34 | 34 | 51 | 51 |
| [`pandas.api.typing.Rolling`](../objects/api.typing/Rolling.md) | 24 | 24 | 39 | 39 |
| [`pandas.api.typing.RollingGroupBy`](../objects/api.typing/RollingGroupBy.md) | 24 | 24 | 39 | 39 |
| [`pandas.api.typing.SASReader`](../objects/api.typing/SASReader.md) | 2 | 2 | 16 | 16 |
| [`pandas.api.typing.SeriesGroupBy`](../objects/api.typing/SeriesGroupBy.md) | 68 | 68 | 85 | 85 |
| [`pandas.api.typing.StataReader`](../objects/api.typing/StataReader.md) | 6 | 6 | 21 | 21 |
| [`pandas.api.typing.TimeGrouper`](../objects/api.typing/TimeGrouper.md) | 0 | 0 | 16 | 16 |
| [`pandas.api.typing.TimedeltaIndexResamplerGroupBy`](../objects/api.typing/TimedeltaIndexResamplerGroupBy.md) | 34 | 34 | 58 | 58 |
| [`pandas.api.typing.Window`](../objects/api.typing/Window.md) | 8 | 8 | 23 | 23 |
| [`pandas.api.typing.aliases.ReadBuffer`](../objects/api.typing.aliases/ReadBuffer.md) | 4 | 4 | 4 | 4 |
| [`pandas.api.typing.aliases.ReadCsvBuffer`](../objects/api.typing.aliases/ReadCsvBuffer.md) | 7 | 7 | 8 | 8 |
| [`pandas.api.typing.aliases.ReadPickleBuffer`](../objects/api.typing.aliases/ReadPickleBuffer.md) | 5 | 5 | 5 | 5 |
| [`pandas.api.typing.aliases.SequenceNotStr`](../objects/api.typing.aliases/SequenceNotStr.md) | 2 | 2 | 7 | 7 |
| [`pandas.api.typing.aliases.WriteBuffer`](../objects/api.typing.aliases/WriteBuffer.md) | 5 | 5 | 5 | 5 |
| [`pandas.api.typing.aliases.WriteExcelBuffer`](../objects/api.typing.aliases/WriteExcelBuffer.md) | 6 | 6 | 6 | 6 |
| [`pandas.arrays.ArrowExtensionArray`](../objects/arrays/ArrowExtensionArray.md) | 51 | 51 | 109 | 109 |
| [`pandas.arrays.ArrowStringArray`](../objects/arrays/ArrowStringArray.md) | 51 | 51 | 109 | 109 |
| [`pandas.arrays.BooleanArray`](../objects/arrays/BooleanArray.md) | 52 | 52 | 109 | 109 |
| [`pandas.arrays.Categorical`](../objects/arrays/Categorical.md) | 61 | 61 | 96 | 96 |
| [`pandas.arrays.DatetimeArray`](../objects/arrays/DatetimeArray.md) | 91 | 91 | 147 | 147 |
| [`pandas.arrays.FloatingArray`](../objects/arrays/FloatingArray.md) | 52 | 52 | 109 | 109 |
| [`pandas.arrays.IntegerArray`](../objects/arrays/IntegerArray.md) | 52 | 52 | 109 | 109 |
| [`pandas.arrays.IntervalArray`](../objects/arrays/IntervalArray.md) | 58 | 58 | 90 | 90 |
| [`pandas.arrays.NumpyExtensionArray`](../objects/arrays/NumpyExtensionArray.md) | 52 | 52 | 110 | 110 |
| [`pandas.arrays.PeriodArray`](../objects/arrays/PeriodArray.md) | 70 | 70 | 127 | 127 |
| [`pandas.arrays.SparseArray`](../objects/arrays/SparseArray.md) | 62 | 62 | 121 | 121 |
| [`pandas.arrays.StringArray`](../objects/arrays/StringArray.md) | 53 | 53 | 112 | 112 |
| [`pandas.arrays.TimedeltaArray`](../objects/arrays/TimedeltaArray.md) | 64 | 64 | 123 | 123 |
| [`pandas.errors.AbstractMethodError`](../objects/errors/AbstractMethodError.md) | 3 | 3 | 6 | 6 |
| [`pandas.errors.AttributeConflictWarning`](../objects/errors/AttributeConflictWarning.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.CSSWarning`](../objects/errors/CSSWarning.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.CategoricalConversionWarning`](../objects/errors/CategoricalConversionWarning.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.ChainedAssignmentError`](../objects/errors/ChainedAssignmentError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.ClosedFileError`](../objects/errors/ClosedFileError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.DataError`](../objects/errors/DataError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.DatabaseError`](../objects/errors/DatabaseError.md) | 8 | 8 | 8 | 8 |
| [`pandas.errors.DtypeWarning`](../objects/errors/DtypeWarning.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.DuplicateLabelError`](../objects/errors/DuplicateLabelError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.EmptyDataError`](../objects/errors/EmptyDataError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.IncompatibilityWarning`](../objects/errors/IncompatibilityWarning.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.IncompatibleFrequency`](../objects/errors/IncompatibleFrequency.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.IndexingError`](../objects/errors/IndexingError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.IntCastingNaNError`](../objects/errors/IntCastingNaNError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.InvalidColumnName`](../objects/errors/InvalidColumnName.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.InvalidComparison`](../objects/errors/InvalidComparison.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.InvalidIndexError`](../objects/errors/InvalidIndexError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.InvalidVersion`](../objects/errors/InvalidVersion.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.LossySetitemError`](../objects/errors/LossySetitemError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.MergeError`](../objects/errors/MergeError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.NoBufferPresent`](../objects/errors/NoBufferPresent.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.NullFrequencyError`](../objects/errors/NullFrequencyError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.NumExprClobberingError`](../objects/errors/NumExprClobberingError.md) | 4 | 4 | 4 | 4 |
| [`pandas.errors.NumbaUtilError`](../objects/errors/NumbaUtilError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.OptionError`](../objects/errors/OptionError.md) | 5 | 5 | 5 | 5 |
| [`pandas.errors.OutOfBoundsDatetime`](../objects/errors/OutOfBoundsDatetime.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.OutOfBoundsTimedelta`](../objects/errors/OutOfBoundsTimedelta.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.Pandas4Warning`](../objects/errors/Pandas4Warning.md) | 4 | 4 | 4 | 4 |
| [`pandas.errors.Pandas5Warning`](../objects/errors/Pandas5Warning.md) | 4 | 4 | 4 | 4 |
| [`pandas.errors.PandasChangeWarning`](../objects/errors/PandasChangeWarning.md) | 4 | 4 | 4 | 4 |
| [`pandas.errors.PandasDeprecationWarning`](../objects/errors/PandasDeprecationWarning.md) | 4 | 4 | 4 | 4 |
| [`pandas.errors.PandasFutureWarning`](../objects/errors/PandasFutureWarning.md) | 4 | 4 | 4 | 4 |
| [`pandas.errors.PandasPendingDeprecationWarning`](../objects/errors/PandasPendingDeprecationWarning.md) | 4 | 4 | 4 | 4 |
| [`pandas.errors.ParserError`](../objects/errors/ParserError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.ParserWarning`](../objects/errors/ParserWarning.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.PerformanceWarning`](../objects/errors/PerformanceWarning.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.PossibleDataLossError`](../objects/errors/PossibleDataLossError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.PossiblePrecisionLoss`](../objects/errors/PossiblePrecisionLoss.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.PyperclipException`](../objects/errors/PyperclipException.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.PyperclipWindowsException`](../objects/errors/PyperclipWindowsException.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.SpecificationError`](../objects/errors/SpecificationError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.UndefinedVariableError`](../objects/errors/UndefinedVariableError.md) | 4 | 4 | 4 | 4 |
| [`pandas.errors.UnsortedIndexError`](../objects/errors/UnsortedIndexError.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.UnsupportedFunctionCall`](../objects/errors/UnsupportedFunctionCall.md) | 3 | 3 | 3 | 3 |
| [`pandas.errors.ValueLabelTypeMismatch`](../objects/errors/ValueLabelTypeMismatch.md) | 3 | 3 | 3 | 3 |
| [`pandas.io.api.ExcelFile`](../objects/io.api/ExcelFile.md) | 9 | 9 | 14 | 14 |
| [`pandas.io.api.ExcelWriter`](../objects/io.api/ExcelWriter.md) | 9 | 9 | 12 | 12 |
| [`pandas.io.api.HDFStore`](../objects/io.api/HDFStore.md) | 24 | 24 | 35 | 35 |
| [`pandas.io.excel.ExcelFile`](../objects/io.excel/ExcelFile.md) | 9 | 9 | 14 | 14 |
| [`pandas.io.excel.ExcelWriter`](../objects/io.excel/ExcelWriter.md) | 9 | 9 | 12 | 12 |
| [`pandas.io.formats.style.Styler`](../objects/io.formats.style/Styler.md) | 46 | 46 | 75 | 75 |
| [`pandas.io.parsers.TextFileReader`](../objects/io.parsers/TextFileReader.md) | 3 | 3 | 13 | 13 |
| [`pandas.io.parsers.readers.TextFileReader`](../objects/io.parsers.readers/TextFileReader.md) | 3 | 3 | 13 | 13 |
| [`pandas.io.sas.sas7bdat.SAS7BDATReader`](../objects/io.sas.sas7bdat/SAS7BDATReader.md) | 5 | 5 | 36 | 36 |
| [`pandas.io.sas.sas_xport.XportReader`](../objects/io.sas.sas_xport/XportReader.md) | 3 | 3 | 16 | 16 |
| [`pandas.io.sql.SQLTable`](../objects/io.sql/SQLTable.md) | 6 | 6 | 21 | 21 |
| [`pandas.io.stata.StataReader`](../objects/io.stata/StataReader.md) | 6 | 6 | 21 | 21 |
| [`pandas.io.stata.StataWriter`](../objects/io.stata/StataWriter.md) | 1 | 1 | 20 | 20 |
| [`pandas.offsets.BDay`](../objects/offsets/BDay.md) | 22 | 22 | 41 | 41 |
| [`pandas.offsets.BHalfYearBegin`](../objects/offsets/BHalfYearBegin.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.BHalfYearEnd`](../objects/offsets/BHalfYearEnd.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.BMonthBegin`](../objects/offsets/BMonthBegin.md) | 18 | 18 | 37 | 37 |
| [`pandas.offsets.BMonthEnd`](../objects/offsets/BMonthEnd.md) | 18 | 18 | 37 | 37 |
| [`pandas.offsets.BQuarterBegin`](../objects/offsets/BQuarterBegin.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.BQuarterEnd`](../objects/offsets/BQuarterEnd.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.BYearBegin`](../objects/offsets/BYearBegin.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.BYearEnd`](../objects/offsets/BYearEnd.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.BaseOffset`](../objects/offsets/BaseOffset.md) | 18 | 18 | 36 | 36 |
| [`pandas.offsets.BusinessDay`](../objects/offsets/BusinessDay.md) | 22 | 22 | 41 | 41 |
| [`pandas.offsets.BusinessHour`](../objects/offsets/BusinessHour.md) | 24 | 24 | 43 | 43 |
| [`pandas.offsets.BusinessMonthBegin`](../objects/offsets/BusinessMonthBegin.md) | 18 | 18 | 37 | 37 |
| [`pandas.offsets.BusinessMonthEnd`](../objects/offsets/BusinessMonthEnd.md) | 18 | 18 | 37 | 37 |
| [`pandas.offsets.CBMonthBegin`](../objects/offsets/CBMonthBegin.md) | 23 | 23 | 42 | 42 |
| [`pandas.offsets.CBMonthEnd`](../objects/offsets/CBMonthEnd.md) | 23 | 23 | 42 | 42 |
| [`pandas.offsets.CDay`](../objects/offsets/CDay.md) | 22 | 22 | 41 | 41 |
| [`pandas.offsets.CustomBusinessDay`](../objects/offsets/CustomBusinessDay.md) | 22 | 22 | 41 | 41 |
| [`pandas.offsets.CustomBusinessHour`](../objects/offsets/CustomBusinessHour.md) | 24 | 24 | 43 | 43 |
| [`pandas.offsets.CustomBusinessMonthBegin`](../objects/offsets/CustomBusinessMonthBegin.md) | 23 | 23 | 42 | 42 |
| [`pandas.offsets.CustomBusinessMonthEnd`](../objects/offsets/CustomBusinessMonthEnd.md) | 23 | 23 | 42 | 42 |
| [`pandas.offsets.DateOffset`](../objects/offsets/DateOffset.md) | 18 | 18 | 38 | 38 |
| [`pandas.offsets.Day`](../objects/offsets/Day.md) | 18 | 18 | 37 | 37 |
| [`pandas.offsets.Easter`](../objects/offsets/Easter.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.FY5253`](../objects/offsets/FY5253.md) | 23 | 23 | 42 | 42 |
| [`pandas.offsets.FY5253Quarter`](../objects/offsets/FY5253Quarter.md) | 25 | 25 | 44 | 44 |
| [`pandas.offsets.HalfYearBegin`](../objects/offsets/HalfYearBegin.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.HalfYearEnd`](../objects/offsets/HalfYearEnd.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.Hour`](../objects/offsets/Hour.md) | 18 | 18 | 39 | 39 |
| [`pandas.offsets.LastWeekOfMonth`](../objects/offsets/LastWeekOfMonth.md) | 20 | 20 | 39 | 39 |
| [`pandas.offsets.Micro`](../objects/offsets/Micro.md) | 18 | 18 | 39 | 39 |
| [`pandas.offsets.Milli`](../objects/offsets/Milli.md) | 18 | 18 | 39 | 39 |
| [`pandas.offsets.Minute`](../objects/offsets/Minute.md) | 18 | 18 | 39 | 39 |
| [`pandas.offsets.MonthBegin`](../objects/offsets/MonthBegin.md) | 18 | 18 | 37 | 37 |
| [`pandas.offsets.MonthEnd`](../objects/offsets/MonthEnd.md) | 18 | 18 | 37 | 37 |
| [`pandas.offsets.Nano`](../objects/offsets/Nano.md) | 18 | 18 | 39 | 39 |
| [`pandas.offsets.QuarterBegin`](../objects/offsets/QuarterBegin.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.QuarterEnd`](../objects/offsets/QuarterEnd.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.Second`](../objects/offsets/Second.md) | 18 | 18 | 39 | 39 |
| [`pandas.offsets.SemiMonthBegin`](../objects/offsets/SemiMonthBegin.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.SemiMonthEnd`](../objects/offsets/SemiMonthEnd.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.Tick`](../objects/offsets/Tick.md) | 18 | 18 | 39 | 39 |
| [`pandas.offsets.Week`](../objects/offsets/Week.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.WeekOfMonth`](../objects/offsets/WeekOfMonth.md) | 20 | 20 | 39 | 39 |
| [`pandas.offsets.YearBegin`](../objects/offsets/YearBegin.md) | 19 | 19 | 38 | 38 |
| [`pandas.offsets.YearEnd`](../objects/offsets/YearEnd.md) | 19 | 19 | 38 | 38 |
| [`pandas.plotting.PlotAccessor`](../objects/plotting/PlotAccessor.md) | 11 | 11 | 16 | 16 |
| [`pandas.plotting.plot_params`](../objects/plotting/plot_params.md) | 0 | 0 | 17 | 17 |
| [`pandas.tseries.frequencies.Day`](../objects/tseries.frequencies/Day.md) | 18 | 18 | 37 | 37 |
| [`pandas.tseries.holiday.AbstractHolidayCalendar`](../objects/tseries.holiday/AbstractHolidayCalendar.md) | 7 | 7 | 8 | 8 |
| [`pandas.tseries.holiday.Holiday`](../objects/tseries.holiday/Holiday.md) | 1 | 1 | 12 | 12 |
| [`pandas.tseries.holiday.USFederalHolidayCalendar`](../objects/tseries.holiday/USFederalHolidayCalendar.md) | 7 | 7 | 8 | 8 |
| [`pandas.tseries.offsets.BDay`](../objects/tseries.offsets/BDay.md) | 22 | 22 | 41 | 41 |
| [`pandas.tseries.offsets.BHalfYearBegin`](../objects/tseries.offsets/BHalfYearBegin.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.BHalfYearEnd`](../objects/tseries.offsets/BHalfYearEnd.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.BMonthBegin`](../objects/tseries.offsets/BMonthBegin.md) | 18 | 18 | 37 | 37 |
| [`pandas.tseries.offsets.BMonthEnd`](../objects/tseries.offsets/BMonthEnd.md) | 18 | 18 | 37 | 37 |
| [`pandas.tseries.offsets.BQuarterBegin`](../objects/tseries.offsets/BQuarterBegin.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.BQuarterEnd`](../objects/tseries.offsets/BQuarterEnd.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.BYearBegin`](../objects/tseries.offsets/BYearBegin.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.BYearEnd`](../objects/tseries.offsets/BYearEnd.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.BaseOffset`](../objects/tseries.offsets/BaseOffset.md) | 18 | 18 | 36 | 36 |
| [`pandas.tseries.offsets.BusinessDay`](../objects/tseries.offsets/BusinessDay.md) | 22 | 22 | 41 | 41 |
| [`pandas.tseries.offsets.BusinessHour`](../objects/tseries.offsets/BusinessHour.md) | 24 | 24 | 43 | 43 |
| [`pandas.tseries.offsets.BusinessMonthBegin`](../objects/tseries.offsets/BusinessMonthBegin.md) | 18 | 18 | 37 | 37 |
| [`pandas.tseries.offsets.BusinessMonthEnd`](../objects/tseries.offsets/BusinessMonthEnd.md) | 18 | 18 | 37 | 37 |
| [`pandas.tseries.offsets.CBMonthBegin`](../objects/tseries.offsets/CBMonthBegin.md) | 23 | 23 | 42 | 42 |
| [`pandas.tseries.offsets.CBMonthEnd`](../objects/tseries.offsets/CBMonthEnd.md) | 23 | 23 | 42 | 42 |
| [`pandas.tseries.offsets.CDay`](../objects/tseries.offsets/CDay.md) | 22 | 22 | 41 | 41 |
| [`pandas.tseries.offsets.CustomBusinessDay`](../objects/tseries.offsets/CustomBusinessDay.md) | 22 | 22 | 41 | 41 |
| [`pandas.tseries.offsets.CustomBusinessHour`](../objects/tseries.offsets/CustomBusinessHour.md) | 24 | 24 | 43 | 43 |
| [`pandas.tseries.offsets.CustomBusinessMonthBegin`](../objects/tseries.offsets/CustomBusinessMonthBegin.md) | 23 | 23 | 42 | 42 |
| [`pandas.tseries.offsets.CustomBusinessMonthEnd`](../objects/tseries.offsets/CustomBusinessMonthEnd.md) | 23 | 23 | 42 | 42 |
| [`pandas.tseries.offsets.DateOffset`](../objects/tseries.offsets/DateOffset.md) | 18 | 18 | 38 | 38 |
| [`pandas.tseries.offsets.Day`](../objects/tseries.offsets/Day.md) | 18 | 18 | 37 | 37 |
| [`pandas.tseries.offsets.Easter`](../objects/tseries.offsets/Easter.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.FY5253`](../objects/tseries.offsets/FY5253.md) | 23 | 23 | 42 | 42 |
| [`pandas.tseries.offsets.FY5253Quarter`](../objects/tseries.offsets/FY5253Quarter.md) | 25 | 25 | 44 | 44 |
| [`pandas.tseries.offsets.HalfYearBegin`](../objects/tseries.offsets/HalfYearBegin.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.HalfYearEnd`](../objects/tseries.offsets/HalfYearEnd.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.Hour`](../objects/tseries.offsets/Hour.md) | 18 | 18 | 39 | 39 |
| [`pandas.tseries.offsets.LastWeekOfMonth`](../objects/tseries.offsets/LastWeekOfMonth.md) | 20 | 20 | 39 | 39 |
| [`pandas.tseries.offsets.Micro`](../objects/tseries.offsets/Micro.md) | 18 | 18 | 39 | 39 |
| [`pandas.tseries.offsets.Milli`](../objects/tseries.offsets/Milli.md) | 18 | 18 | 39 | 39 |
| [`pandas.tseries.offsets.Minute`](../objects/tseries.offsets/Minute.md) | 18 | 18 | 39 | 39 |
| [`pandas.tseries.offsets.MonthBegin`](../objects/tseries.offsets/MonthBegin.md) | 18 | 18 | 37 | 37 |
| [`pandas.tseries.offsets.MonthEnd`](../objects/tseries.offsets/MonthEnd.md) | 18 | 18 | 37 | 37 |
| [`pandas.tseries.offsets.Nano`](../objects/tseries.offsets/Nano.md) | 18 | 18 | 39 | 39 |
| [`pandas.tseries.offsets.QuarterBegin`](../objects/tseries.offsets/QuarterBegin.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.QuarterEnd`](../objects/tseries.offsets/QuarterEnd.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.Second`](../objects/tseries.offsets/Second.md) | 18 | 18 | 39 | 39 |
| [`pandas.tseries.offsets.SemiMonthBegin`](../objects/tseries.offsets/SemiMonthBegin.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.SemiMonthEnd`](../objects/tseries.offsets/SemiMonthEnd.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.Tick`](../objects/tseries.offsets/Tick.md) | 18 | 18 | 39 | 39 |
| [`pandas.tseries.offsets.Week`](../objects/tseries.offsets/Week.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.WeekOfMonth`](../objects/tseries.offsets/WeekOfMonth.md) | 20 | 20 | 39 | 39 |
| [`pandas.tseries.offsets.YearBegin`](../objects/tseries.offsets/YearBegin.md) | 19 | 19 | 38 | 38 |
| [`pandas.tseries.offsets.YearEnd`](../objects/tseries.offsets/YearEnd.md) | 19 | 19 | 38 | 38 |
| [`pandas.util.version.InvalidVersion`](../objects/util.version/InvalidVersion.md) | 3 | 3 | 3 | 3 |
| [`pandas.util.version.Version`](../objects/util.version/Version.md) | 14 | 14 | 23 | 23 |
