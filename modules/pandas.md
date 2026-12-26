# `pandas`

[All topics](../README.md) · [Module map](README.md) · [Objects](../objects/README.md) · [Audit guide](../guide.md)

Follow a linked name for its review. Import visibility alone does not establish a public guarantee.

[Access](#section-access) · [Classes](#section-classes) · [Data and attributes](#section-data-and-attributes) · [Submodules](#section-submodules) · [Functions](#section-functions) · [Other visible names](#section-other-visible-names)

<a id="section-access"></a>

## Access

- [ ] <a id="pandas"></a>[`pandas`](https://pandas.pydata.org/pandas-docs/version/3.1/index.html#module-pandas) Check fresh import, exported names, lazy attributes and optional dependency behavior. [Settings](../interfaces/environment.md#pandas-copy-on-write) · [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/__init__.py#L1)

<a id="section-classes"></a>

## Classes

- [`pandas.ArrowDtype`](../reference/arrays.md#arrowdtype)
- [`pandas.BooleanDtype`](../reference/arrays.md#booleandtype)
- [`pandas.Categorical`](../reference/arrays.md#categorical)
- [`pandas.CategoricalDtype`](../reference/arrays.md#categoricaldtype)
- [`pandas.CategoricalIndex`](../reference/indexing.md#categoricalindex)
- [`pandas.DataFrame`](../reference/frame.md#dataframe)
- [ ] <a id="dateoffset"></a>[`pandas.DateOffset`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.tseries.offsets.DateOffset.html#pandas.tseries.offsets.DateOffset) Distinguish calendar shifts from elapsed durations. Test singular replacement fields, plural increments and normalization. [Members](../objects/pandas/DateOffset.md) · [Alias target](../reference/offset_frequency.md#tseries-offsets-dateoffset) · [Choices](../interfaces/modes/members.pandas.md#dateoffset-normalize-false) · [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslibs/offsets.pyx#L2336) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/indexes/datetimes/test_date_range.py#L808)
- [`pandas.DatetimeIndex`](../reference/indexing.md#datetimeindex)
- [`pandas.DatetimeTZDtype`](../reference/arrays.md#datetimetzdtype)
- [`pandas.ExcelFile`](../reference/io.md#excelfile)
- [`pandas.ExcelWriter`](../reference/io.md#excelwriter)
- [`pandas.Flags`](../reference/series.md#flags)
- [`pandas.Float32Dtype`](../reference/arrays.md#float32dtype)
- [`pandas.Float64Dtype`](../reference/arrays.md#float64dtype)
- [`pandas.Grouper`](../reference/groupby.md#grouper)
- [ ] <a id="hdfstore"></a>[`pandas.HDFStore`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pytables.py#L556) Verify key paths, store modes, locking and cleanup on failure using independent scratch stores. [Members](../objects/pandas/HDFStore.md) · [Choices](../interfaces/modes/members.pandas.md#hdfstore-complib-blosc) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/pytables/test_categorical.py#L396)
- [`pandas.Index`](../reference/indexing.md#index)
- [`pandas.Int16Dtype`](../reference/arrays.md#int16dtype)
- [`pandas.Int32Dtype`](../reference/arrays.md#int32dtype)
- [`pandas.Int64Dtype`](../reference/arrays.md#int64dtype)
- [`pandas.Int8Dtype`](../reference/arrays.md#int8dtype)
- [`pandas.Interval`](../reference/arrays.md#interval)
- [`pandas.IntervalDtype`](../reference/arrays.md#intervaldtype)
- [`pandas.IntervalIndex`](../reference/indexing.md#intervalindex)
- [`pandas.MultiIndex`](../reference/indexing.md#multiindex)
- [`pandas.NamedAgg`](../reference/groupby.md#namedagg)
- [ ] <a id="namedfunc"></a>[`pandas.NamedFunc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/generic.py#L109) Resolve the input column and pass extra arguments to the aggregation. Check the output label and the sequence of callback inputs. [Members](../objects/pandas/NamedFunc.md) · [Alias target](../reference/groupby.md#namedagg) · [Callbacks](../interfaces/callbacks.md#namedfunc-aggfunc) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/aggregate/test_aggregate.py#L913)
- [`pandas.Period`](../reference/arrays.md#period)
- [`pandas.PeriodDtype`](../reference/arrays.md#perioddtype)
- [`pandas.PeriodIndex`](../reference/indexing.md#periodindex)
- [`pandas.RangeIndex`](../reference/indexing.md#rangeindex)
- [`pandas.Series`](../reference/series.md#series)
- [`pandas.SparseDtype`](../reference/arrays.md#sparsedtype)
- [`pandas.StringDtype`](../reference/arrays.md#stringdtype)
- [`pandas.Timedelta`](../reference/arrays.md#timedelta)
- [`pandas.TimedeltaIndex`](../reference/indexing.md#timedeltaindex)
- [`pandas.Timestamp`](../reference/arrays.md#timestamp)
- [`pandas.UInt16Dtype`](../reference/arrays.md#uint16dtype)
- [`pandas.UInt32Dtype`](../reference/arrays.md#uint32dtype)
- [`pandas.UInt64Dtype`](../reference/arrays.md#uint64dtype)
- [`pandas.UInt8Dtype`](../reference/arrays.md#uint8dtype)

<a id="section-data-and-attributes"></a>

## Data and attributes

- [`pandas.IndexSlice`](../reference/indexing.md#indexslice)
- [`pandas.NA`](../reference/missing_value.md#na)
- [`pandas.NaT`](../reference/missing_value.md#nat)
- [ ] <a id="git-version"></a>[`pandas.__git_version__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/__init__.py#L180) Compare the installed distribution, import path and release metadata. Check reproducibility when the source checkout is absent. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/test_common.py#L184)
- [ ] <a id="version"></a>[`pandas.__version__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/__init__.py#L179) Compare the installed distribution, import path and release metadata. Check reproducibility when the source checkout is absent. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/test_common.py#L190)
- [ ] <a id="options"></a>[`pandas.options`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_config/config.py#L460) Resolve every option through its dotted attribute path. Compare with the option functions and check restoration after leaving a context. [Options](../interfaces/options.md#options-compute-use-bottleneck) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/config/test_localization.py#L166)

<a id="section-submodules"></a>

## Submodules

- [`pandas.api`](pandas.api.md#api)
- [`pandas.arrays`](pandas.arrays.md#arrays)
- [`pandas.errors`](pandas.errors.md#errors)
- [`pandas.io`](pandas.io.md#io)
- [`pandas.offsets`](pandas.offsets.md#offsets)
- [`pandas.plotting`](pandas.plotting.md#plotting)
- [`pandas.testing`](pandas.testing.md#testing)
- [`pandas.tests`](pandas.tests.md#tests)
- [`pandas.tseries`](pandas.tseries.md#tseries)
- [`pandas.util`](pandas.util.md#util)

<a id="section-functions"></a>

## Functions

- [`pandas.array`](../reference/arrays.md#array)
- [`pandas.bdate_range`](../reference/general_functions.md#bdate-range)
- [`pandas.col`](../reference/general_functions.md#col)
- [`pandas.concat`](../reference/general_functions.md#concat)
- [`pandas.crosstab`](../reference/general_functions.md#crosstab)
- [`pandas.cut`](../reference/general_functions.md#cut)
- [`pandas.date_range`](../reference/general_functions.md#date-range)
- [`pandas.describe_option`](../reference/options.md#describe-option)
- [`pandas.eval`](../reference/general_functions.md#eval)
- [`pandas.factorize`](../reference/general_functions.md#factorize)
- [`pandas.from_dummies`](../reference/general_functions.md#from-dummies)
- [`pandas.get_dummies`](../reference/general_functions.md#get-dummies)
- [`pandas.get_option`](../reference/options.md#get-option)
- [`pandas.infer_freq`](../reference/general_functions.md#infer-freq)
- [`pandas.interval_range`](../reference/general_functions.md#interval-range)
- [`pandas.isna`](../reference/general_functions.md#isna)
- [`pandas.isnull`](../reference/general_functions.md#isnull)
- [`pandas.json_normalize`](../reference/io.md#json-normalize)
- [`pandas.lreshape`](../reference/general_functions.md#lreshape)
- [`pandas.melt`](../reference/general_functions.md#melt)
- [`pandas.merge`](../reference/general_functions.md#merge)
- [`pandas.merge_asof`](../reference/general_functions.md#merge-asof)
- [`pandas.merge_ordered`](../reference/general_functions.md#merge-ordered)
- [`pandas.notna`](../reference/general_functions.md#notna)
- [`pandas.notnull`](../reference/general_functions.md#notnull)
- [`pandas.option_context`](../reference/options.md#option-context)
- [`pandas.period_range`](../reference/general_functions.md#period-range)
- [`pandas.pivot`](../reference/general_functions.md#pivot)
- [`pandas.pivot_table`](../reference/general_functions.md#pivot-table)
- [`pandas.qcut`](../reference/general_functions.md#qcut)
- [`pandas.read_clipboard`](../reference/io.md#read-clipboard)
- [`pandas.read_csv`](../reference/io.md#read-csv)
- [`pandas.read_excel`](../reference/io.md#read-excel)
- [`pandas.read_feather`](../reference/io.md#read-feather)
- [`pandas.read_fwf`](../reference/io.md#read-fwf)
- [`pandas.read_hdf`](../reference/io.md#read-hdf)
- [`pandas.read_html`](../reference/io.md#read-html)
- [`pandas.read_iceberg`](../reference/io.md#read-iceberg)
- [`pandas.read_json`](../reference/io.md#read-json)
- [`pandas.read_orc`](../reference/io.md#read-orc)
- [`pandas.read_parquet`](../reference/io.md#read-parquet)
- [`pandas.read_pickle`](../reference/io.md#read-pickle)
- [`pandas.read_sas`](../reference/io.md#read-sas)
- [`pandas.read_spss`](../reference/io.md#read-spss)
- [`pandas.read_sql`](../reference/io.md#read-sql)
- [`pandas.read_sql_query`](../reference/io.md#read-sql-query)
- [`pandas.read_sql_table`](../reference/io.md#read-sql-table)
- [`pandas.read_stata`](../reference/io.md#read-stata)
- [`pandas.read_table`](../reference/io.md#read-table)
- [`pandas.read_xml`](../reference/io.md#read-xml)
- [`pandas.reset_option`](../reference/options.md#reset-option)
- [`pandas.set_eng_float_format`](../reference/options.md#set-eng-float-format)
- [`pandas.set_option`](../reference/options.md#set-option)
- [`pandas.show_versions`](../reference/testing.md#show-versions)
- [`pandas.test`](../reference/testing.md#test)
- [`pandas.timedelta_range`](../reference/general_functions.md#timedelta-range)
- [`pandas.to_datetime`](../reference/general_functions.md#to-datetime)
- [`pandas.to_numeric`](../reference/general_functions.md#to-numeric)
- [ ] <a id="to-pickle"></a>[`pandas.to_pickle`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/pickle.py#L33) Round trip a trusted local object with extension dtypes, a named index and missing values. Check protocol and compression compatibility. [Choices](../interfaces/modes/members.pandas.md#to-pickle-compression-bz2) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/io/test_pickle.py#L217)
- [`pandas.to_timedelta`](../reference/general_functions.md#to-timedelta)
- [`pandas.unique`](../reference/general_functions.md#unique)
- [`pandas.wide_to_long`](../reference/general_functions.md#wide-to-long)

<a id="section-other-visible-names"></a>

## Other visible names

- [ ] <a id="compat"></a>[`pandas.compat`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/compat/__init__.py#L1) (exposed) Check attribute access and direct import independently. Record the providing module and its exports.
- [ ] <a id="core"></a>[`pandas.core`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/__init__.py#L1) (exposed) Check attribute access and direct import independently. Record the providing module and its exports. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/apply/test_frame_apply_relabeling.py#L104)
- [ ] <a id="pandas-2"></a>[`pandas.pandas`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/__init__.py#L1) (exposed) Check attribute access and direct import independently. Record the providing module and its exports.
