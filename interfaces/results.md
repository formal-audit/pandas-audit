# Result fields and conditions

[All topics](../README.md) · [Index](README.md) · [Evidence](results.csv) · [Audit guide](../guide.md)

Check the return type before indexing it. Use the indicated options to obtain tuple fields and check yielded values separately from a final return.

[DataFrame.align](#section-pandas-dataframe-align) · [DataFrame.items](#section-pandas-dataframe-items) · [DataFrame.iterrows](#section-pandas-dataframe-iterrows) · [DataFrame.rolling](#section-pandas-dataframe-rolling) · [HDFStore.select](#section-pandas-hdfstore-select) · [HDFStore.select_as_multiple](#section-pandas-hdfstore-select-as-multiple) · [HDFStore.walk](#section-pandas-hdfstore-walk) · [Index.factorize](#section-pandas-index-factorize) · [Index.get_indexer_non_unique](#section-pandas-index-get-indexer-non-unique) · [Index.join](#section-pandas-index-join) · [Index.reindex](#section-pandas-index-reindex) · [Index.sort_values](#section-pandas-index-sort-values) · [MultiIndex.get_loc_level](#section-pandas-multiindex-get-loc-level) · [MultiIndex.sortlevel](#section-pandas-multiindex-sortlevel) · [Series.align](#section-pandas-series-align) · [Series.divmod](#section-pandas-series-divmod) · [Series.dt.components](#section-pandas-series-dt-components) · [Series.dt.isocalendar](#section-pandas-series-dt-isocalendar) · [Series.factorize](#section-pandas-series-factorize) · [Series.rdivmod](#section-pandas-series-rdivmod) · [Series.rolling](#section-pandas-series-rolling) · [Series.sparse.to_coo](#section-pandas-series-sparse-to-coo) · [Timedelta.components](#section-pandas-timedelta-components) · [TimedeltaIndex.components](#section-pandas-timedeltaindex-components) · [Timestamp.isocalendar](#section-pandas-timestamp-isocalendar) · [api.extensions.ExtensionArray._explode](#section-pandas-api-extensions-extensionarray-explode) · [api.extensions.ExtensionArray._values_for_factorize](#section-pandas-api-extensions-extensionarray-values-for-factorize) · [api.extensions.ExtensionArray.factorize](#section-pandas-api-extensions-extensionarray-factorize) · [cut](#section-pandas-cut) · [factorize](#section-pandas-factorize) · [io.sas.sas_xport.XportReader.fields](#section-pandas-io-sas-sas-xport-xportreader-fields) · [io.sas.sas_xport.XportReader.file_info](#section-pandas-io-sas-sas-xport-xportreader-file-info) · [io.sas.sas_xport.XportReader.member_info](#section-pandas-io-sas-sas-xport-xportreader-member-info) · [qcut](#section-pandas-qcut) · [read_csv](#section-pandas-read-csv) · [read_excel](#section-pandas-read-excel) · [read_fwf](#section-pandas-read-fwf) · [read_hdf](#section-pandas-read-hdf) · [read_json](#section-pandas-read-json) · [read_sas](#section-pandas-read-sas) · [read_sql](#section-pandas-read-sql) · [read_sql_query](#section-pandas-read-sql-query) · [read_sql_table](#section-pandas-read-sql-table) · [read_stata](#section-pandas-read-stata) · [read_table](#section-pandas-read-table)

<a id="section-pandas-dataframe-align"></a>

## [`pandas.DataFrame.align`](../reference/frame.md#dataframe-align)

- [ ] <a id="dataframe-align-0"></a>`pandas.DataFrame.align()[0]` Check the left against the companion outputs. Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes.
- [ ] <a id="dataframe-align-1"></a>`pandas.DataFrame.align()[1]` Check the right against the companion outputs. Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes.

<a id="section-pandas-dataframe-items"></a>

## [`pandas.DataFrame.items`](../reference/frame.md#dataframe-items)

- [ ] <a id="next-pandas-dataframe-items-0"></a>`next(pandas.DataFrame.items())[0]` Check `label` against the input and the companion fields. Compare iteration order, labels and values with direct indexing, including duplicates and empty input.
- [ ] <a id="next-pandas-dataframe-items-1"></a>`next(pandas.DataFrame.items())[1]` Check `content` against the input and the companion fields. Compare iteration order, labels and values with direct indexing, including duplicates and empty input.

<a id="section-pandas-dataframe-iterrows"></a>

## [`pandas.DataFrame.iterrows`](../reference/frame.md#dataframe-iterrows)

- [ ] <a id="next-pandas-dataframe-iterrows-0"></a>`next(pandas.DataFrame.iterrows())[0]` Check `index` against the input and the companion fields. Compare each row with its source columns. Check mixed-dtype coercion and whether writes propagate.
- [ ] <a id="next-pandas-dataframe-iterrows-1"></a>`next(pandas.DataFrame.iterrows())[1]` Check `data` against the input and the companion fields. Compare each row with its source columns. Check mixed-dtype coercion and whether writes propagate.

<a id="section-pandas-dataframe-rolling"></a>

## [`pandas.DataFrame.rolling`](../reference/frame.md#dataframe-rolling)

- [ ] <a id="dataframe-rolling-win-type"></a>`pandas.DataFrame.rolling(win_type=...)` Check the result type and the return on omission. Enumerate each window from its bounds. Check closure, centering, step, minimum observations and irregular timestamps. [`pandas.api.typing.Window`](../modules/pandas.api.typing.md#api-typing-window)

<a id="section-pandas-hdfstore-select"></a>

## [`pandas.HDFStore.select`](../reference/io.md#hdfstore-select)

- [ ] <a id="hdfstore-select-chunksize"></a>`pandas.HDFStore.select(chunksize=...)` Check the result type and the return on omission. Apply the predicate to an in-memory copy and compare row coordinates, order, projected fields and missing entries. [`pandas.io.pytables.TableIterator`](../modules/pandas.io.pytables.md#io-pytables-tableiterator)

<a id="section-pandas-hdfstore-select-as-multiple"></a>

## [`pandas.HDFStore.select_as_multiple`](../reference/io.md#hdfstore-select-as-multiple)

- [ ] <a id="hdfstore-select-as-multiple-chunksize"></a>`pandas.HDFStore.select_as_multiple(chunksize=...)` Check the result type and the return on omission. Apply the predicate to an in-memory copy and compare row coordinates, order, projected fields and missing entries. [`pandas.io.pytables.TableIterator`](../modules/pandas.io.pytables.md#io-pytables-tableiterator)

<a id="section-pandas-hdfstore-walk"></a>

## [`pandas.HDFStore.walk`](../reference/io.md#hdfstore-walk)

- [ ] <a id="next-pandas-hdfstore-walk-0"></a>`next(pandas.HDFStore.walk())[0]` Check `path` against the input and the companion fields. Compare nested paths, metadata and order with a known file tree, including non-pandas nodes.
- [ ] <a id="next-pandas-hdfstore-walk-1"></a>`next(pandas.HDFStore.walk())[1]` Check `groups` against the input and the companion fields. Compare nested paths, metadata and order with a known file tree, including non-pandas nodes.
- [ ] <a id="next-pandas-hdfstore-walk-2"></a>`next(pandas.HDFStore.walk())[2]` Check `leaves` against the input and the companion fields. Compare nested paths, metadata and order with a known file tree, including non-pandas nodes.

<a id="section-pandas-index-factorize"></a>

## [`pandas.Index.factorize`](../reference/indexing.md#index-factorize)

- [ ] <a id="index-factorize-0"></a>`pandas.Index.factorize()[0]` Check `codes` against the input and the companion fields. Rebuild nonmissing values by taking the returned uniques at their codes. Verify the missing sentinel and ordering.
- [ ] <a id="index-factorize-1"></a>`pandas.Index.factorize()[1]` Check `uniques` against the input and the companion fields. Rebuild nonmissing values by taking the returned uniques at their codes. Verify the missing sentinel and ordering.

<a id="section-pandas-index-get-indexer-non-unique"></a>

## [`pandas.Index.get_indexer_non_unique`](../reference/indexing.md#index-get-indexer-non-unique)

- [ ] <a id="index-get-indexer-non-unique-0"></a>`pandas.Index.get_indexer_non_unique()[0]` Check `indexer` against the input and the companion fields. Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately.
- [ ] <a id="index-get-indexer-non-unique-1"></a>`pandas.Index.get_indexer_non_unique()[1]` Check `missing` against the input and the companion fields. Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately.

<a id="section-pandas-index-join"></a>

## [`pandas.Index.join`](../reference/indexing.md#index-join)

- [ ] <a id="index-join-return-indexers-true-0"></a>`pandas.Index.join(return_indexers=True)[0]` Check the index against the companion outputs. Enumerate matching positions on both sides for each join type. Verify returned labels and optional indexers.
- [ ] <a id="index-join-return-indexers-true-1"></a>`pandas.Index.join(return_indexers=True)[1]` Check the left positions against the companion outputs. Enumerate matching positions on both sides for each join type. Verify returned labels and optional indexers.
- [ ] <a id="index-join-return-indexers-true-2"></a>`pandas.Index.join(return_indexers=True)[2]` Check the right positions against the companion outputs. Enumerate matching positions on both sides for each join type. Verify returned labels and optional indexers.

<a id="section-pandas-index-reindex"></a>

## [`pandas.Index.reindex`](../reference/indexing.md#index-reindex)

- [ ] <a id="index-reindex-0"></a>`pandas.Index.reindex()[0]` Check `new_index` against the input and the companion fields. Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes.
- [ ] <a id="index-reindex-1"></a>`pandas.Index.reindex()[1]` Check `indexer` against the input and the companion fields. Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes.

<a id="section-pandas-index-sort-values"></a>

## [`pandas.Index.sort_values`](../reference/indexing.md#index-sort-values)

- [ ] <a id="index-sort-values-return-indexer-true-0"></a>`pandas.Index.sort_values(return_indexer=True)[0]` Check `sorted_index` against the input and the companion fields. Compare the ordering with a stable reference permutation. Exercise ties, missing placement, descending order and key functions.
- [ ] <a id="index-sort-values-return-indexer-true-1"></a>`pandas.Index.sort_values(return_indexer=True)[1]` Check `indexer` against the input and the companion fields. Compare the ordering with a stable reference permutation. Exercise ties, missing placement, descending order and key functions.

<a id="section-pandas-multiindex-get-loc-level"></a>

## [`pandas.MultiIndex.get_loc_level`](../reference/indexing.md#multiindex-get-loc-level)

- [ ] <a id="multiindex-get-loc-level-0"></a>`pandas.MultiIndex.get_loc_level()[0]` Check the positions against the companion outputs. Compare scalar, slice and mask results with exact matches on sorted and unsorted axes. Include duplicate and partial keys.
- [ ] <a id="multiindex-get-loc-level-1"></a>`pandas.MultiIndex.get_loc_level()[1]` Check the reduced index against the companion outputs. Compare scalar, slice and mask results with exact matches on sorted and unsorted axes. Include duplicate and partial keys.

<a id="section-pandas-multiindex-sortlevel"></a>

## [`pandas.MultiIndex.sortlevel`](../reference/indexing.md#multiindex-sortlevel)

- [ ] <a id="multiindex-sortlevel-0"></a>`pandas.MultiIndex.sortlevel()[0]` Check `sorted_index` against the input and the companion fields. Decode the resulting tuples, compare ordering and names, and check consistency of levels and codes.
- [ ] <a id="multiindex-sortlevel-1"></a>`pandas.MultiIndex.sortlevel()[1]` Check `indexer` against the input and the companion fields. Decode the resulting tuples, compare ordering and names, and check consistency of levels and codes.

<a id="section-pandas-series-align"></a>

## [`pandas.Series.align`](../reference/series.md#series-align)

- [ ] <a id="series-align-0"></a>`pandas.Series.align()[0]` Check the left against the companion outputs. Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes.
- [ ] <a id="series-align-1"></a>`pandas.Series.align()[1]` Check the right against the companion outputs. Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes.

<a id="section-pandas-series-divmod"></a>

## [`pandas.Series.divmod`](../reference/series.md#series-divmod)

- [ ] <a id="series-divmod-0"></a>`pandas.Series.divmod()[0]` Check the quotient against the companion outputs. Match operands by label. Test reversed operands, broadcasting, fill values and positions missing on both sides.
- [ ] <a id="series-divmod-1"></a>`pandas.Series.divmod()[1]` Check the remainder against the companion outputs. Match operands by label. Test reversed operands, broadcasting, fill values and positions missing on both sides.

<a id="section-pandas-series-dt-components"></a>

## [`pandas.Series.dt.components`](../reference/series.md#series-dt-components)

- [ ] <a id="series-dt-components-days"></a>`pandas.Series.dt.components.days` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="series-dt-components-hours"></a>`pandas.Series.dt.components.hours` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="series-dt-components-minutes"></a>`pandas.Series.dt.components.minutes` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="series-dt-components-seconds"></a>`pandas.Series.dt.components.seconds` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="series-dt-components-milliseconds"></a>`pandas.Series.dt.components.milliseconds` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="series-dt-components-microseconds"></a>`pandas.Series.dt.components.microseconds` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="series-dt-components-nanoseconds"></a>`pandas.Series.dt.components.nanoseconds` Reconstruct the signed duration from all components and check the remainder at each unit boundary.

<a id="section-pandas-series-dt-isocalendar"></a>

## [`pandas.Series.dt.isocalendar`](../reference/series.md#series-dt-isocalendar)

- [ ] <a id="series-dt-isocalendar-year"></a>`pandas.Series.dt.isocalendar().year` Check ISO year, week and day against a Gregorian date near New Year. Include a leap week.
- [ ] <a id="series-dt-isocalendar-week"></a>`pandas.Series.dt.isocalendar().week` Check ISO year, week and day against a Gregorian date near New Year. Include a leap week.
- [ ] <a id="series-dt-isocalendar-day"></a>`pandas.Series.dt.isocalendar().day` Check ISO year, week and day against a Gregorian date near New Year. Include a leap week.

<a id="section-pandas-series-factorize"></a>

## [`pandas.Series.factorize`](../reference/series.md#series-factorize)

- [ ] <a id="series-factorize-0"></a>`pandas.Series.factorize()[0]` Check `codes` against the input and the companion fields. Rebuild nonmissing values by taking the returned uniques at their codes. Verify the missing sentinel and ordering.
- [ ] <a id="series-factorize-1"></a>`pandas.Series.factorize()[1]` Check `uniques` against the input and the companion fields. Rebuild nonmissing values by taking the returned uniques at their codes. Verify the missing sentinel and ordering.

<a id="section-pandas-series-rdivmod"></a>

## [`pandas.Series.rdivmod`](../reference/series.md#series-rdivmod)

- [ ] <a id="series-rdivmod-0"></a>`pandas.Series.rdivmod()[0]` Check the quotient against the companion outputs. Match operands by label. Test reversed operands, broadcasting, fill values and positions missing on both sides.
- [ ] <a id="series-rdivmod-1"></a>`pandas.Series.rdivmod()[1]` Check the remainder against the companion outputs. Match operands by label. Test reversed operands, broadcasting, fill values and positions missing on both sides.

<a id="section-pandas-series-rolling"></a>

## [`pandas.Series.rolling`](../reference/series.md#series-rolling)

- [ ] <a id="series-rolling-win-type"></a>`pandas.Series.rolling(win_type=...)` Check the result type and the return on omission. Enumerate each window from its bounds. Check closure, centering, step, minimum observations and irregular timestamps. [`pandas.api.typing.Window`](../modules/pandas.api.typing.md#api-typing-window)

<a id="section-pandas-series-sparse-to-coo"></a>

## [`pandas.Series.sparse.to_coo`](../reference/series.md#series-sparse-to-coo)

- [ ] <a id="series-sparse-to-coo-0"></a>`pandas.Series.sparse.to_coo()[0]` Check `y` against the input and the companion fields. Compare dense coordinates, row and column labels, duplicate coordinates and fill values across conversion.
- [ ] <a id="series-sparse-to-coo-1"></a>`pandas.Series.sparse.to_coo()[1]` Check `rows` against the input and the companion fields. Compare dense coordinates, row and column labels, duplicate coordinates and fill values across conversion.
- [ ] <a id="series-sparse-to-coo-2"></a>`pandas.Series.sparse.to_coo()[2]` Check `columns` against the input and the companion fields. Compare dense coordinates, row and column labels, duplicate coordinates and fill values across conversion.

<a id="section-pandas-timedelta-components"></a>

## [`pandas.Timedelta.components`](../reference/arrays.md#timedelta-components)

- [ ] <a id="timedelta-components-days"></a>`pandas.Timedelta.components.days` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="timedelta-components-hours"></a>`pandas.Timedelta.components.hours` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="timedelta-components-minutes"></a>`pandas.Timedelta.components.minutes` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="timedelta-components-seconds"></a>`pandas.Timedelta.components.seconds` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="timedelta-components-milliseconds"></a>`pandas.Timedelta.components.milliseconds` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="timedelta-components-microseconds"></a>`pandas.Timedelta.components.microseconds` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="timedelta-components-nanoseconds"></a>`pandas.Timedelta.components.nanoseconds` Reconstruct the signed duration from all components and check the remainder at each unit boundary.

<a id="section-pandas-timedeltaindex-components"></a>

## [`pandas.TimedeltaIndex.components`](../reference/indexing.md#timedeltaindex-components)

- [ ] <a id="timedeltaindex-components-days"></a>`pandas.TimedeltaIndex.components.days` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="timedeltaindex-components-hours"></a>`pandas.TimedeltaIndex.components.hours` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="timedeltaindex-components-minutes"></a>`pandas.TimedeltaIndex.components.minutes` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="timedeltaindex-components-seconds"></a>`pandas.TimedeltaIndex.components.seconds` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="timedeltaindex-components-milliseconds"></a>`pandas.TimedeltaIndex.components.milliseconds` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="timedeltaindex-components-microseconds"></a>`pandas.TimedeltaIndex.components.microseconds` Reconstruct the signed duration from all components and check the remainder at each unit boundary.
- [ ] <a id="timedeltaindex-components-nanoseconds"></a>`pandas.TimedeltaIndex.components.nanoseconds` Reconstruct the signed duration from all components and check the remainder at each unit boundary.

<a id="section-pandas-timestamp-isocalendar"></a>

## [`pandas.Timestamp.isocalendar`](../reference/arrays.md#timestamp-isocalendar)

- [ ] <a id="timestamp-isocalendar-year"></a>`pandas.Timestamp.isocalendar().year` Check ISO year, week and day against a Gregorian date near New Year. Include a leap week.
- [ ] <a id="timestamp-isocalendar-week"></a>`pandas.Timestamp.isocalendar().week` Check ISO year, week and day against a Gregorian date near New Year. Include a leap week.
- [ ] <a id="timestamp-isocalendar-weekday"></a>`pandas.Timestamp.isocalendar().weekday` Check ISO year, week and day against a Gregorian date near New Year. Include a leap week.

<a id="section-pandas-api-extensions-extensionarray-explode"></a>

## [`pandas.api.extensions.ExtensionArray._explode`](../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-explode)

- [ ] <a id="api-extensions-extensionarray-explode-0"></a>`pandas.api.extensions.ExtensionArray._explode()[0]` Check `values` against the input and the companion fields. Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype.
- [ ] <a id="api-extensions-extensionarray-explode-1"></a>`pandas.api.extensions.ExtensionArray._explode()[1]` Check `counts` against the input and the companion fields. Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype.

<a id="section-pandas-api-extensions-extensionarray-values-for-factorize"></a>

## [`pandas.api.extensions.ExtensionArray._values_for_factorize`](../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-values-for-factorize)

- [ ] <a id="api-extensions-extensionarray-values-for-factorize-0"></a>`pandas.api.extensions.ExtensionArray._values_for_factorize()[0]` Check `values` against the input and the companion fields. Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype.
- [ ] <a id="api-extensions-extensionarray-values-for-factorize-1"></a>`pandas.api.extensions.ExtensionArray._values_for_factorize()[1]` Check `na_value` against the input and the companion fields. Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype.

<a id="section-pandas-api-extensions-extensionarray-factorize"></a>

## [`pandas.api.extensions.ExtensionArray.factorize`](../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-factorize)

- [ ] <a id="api-extensions-extensionarray-factorize-0"></a>`pandas.api.extensions.ExtensionArray.factorize()[0]` Check `codes` against the input and the companion fields. Rebuild nonmissing values by taking the returned uniques at their codes. Verify the missing sentinel and ordering.
- [ ] <a id="api-extensions-extensionarray-factorize-1"></a>`pandas.api.extensions.ExtensionArray.factorize()[1]` Check `uniques` against the input and the companion fields. Rebuild nonmissing values by taking the returned uniques at their codes. Verify the missing sentinel and ordering.

<a id="section-pandas-cut"></a>

## [`pandas.cut`](../reference/general_functions.md#cut)

- [ ] <a id="cut-retbins-true-0"></a>`pandas.cut(retbins=True)[0]` Check `out` against the input and the companion fields. Check points below, on and above every boundary. Verify endpoint coverage and the returned bin edges.
- [ ] <a id="cut-retbins-true-1"></a>`pandas.cut(retbins=True)[1]` Check `bins` against the input and the companion fields. Check points below, on and above every boundary. Verify endpoint coverage and the returned bin edges.

<a id="section-pandas-factorize"></a>

## [`pandas.factorize`](../reference/general_functions.md#factorize)

- [ ] <a id="factorize-0"></a>`pandas.factorize()[0]` Check `codes` against the input and the companion fields. Rebuild nonmissing values by taking the returned uniques at their codes. Verify the missing sentinel and ordering.
- [ ] <a id="factorize-1"></a>`pandas.factorize()[1]` Check `uniques` against the input and the companion fields. Rebuild nonmissing values by taking the returned uniques at their codes. Verify the missing sentinel and ordering.

<a id="section-pandas-io-sas-sas-xport-xportreader-fields"></a>

## [`pandas.io.sas.sas_xport.XportReader.fields`](../objects/io.sas.sas_xport/XportReader.md#io-sas-sas-xport-xportreader-fields)

- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-ntype"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['ntype']` Compare the XPORT metadata field `ntype` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-nhfun"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['nhfun']` Compare the XPORT metadata field `nhfun` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-field-length"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['field_length']` Compare the XPORT metadata field `field_length` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-nvar0"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['nvar0']` Compare the XPORT metadata field `nvar0` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-name"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['name']` Compare the XPORT metadata field `name` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-label"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['label']` Compare the XPORT metadata field `label` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-nform"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['nform']` Compare the XPORT metadata field `nform` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-nfl"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['nfl']` Compare the XPORT metadata field `nfl` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-num-decimals"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['num_decimals']` Compare the XPORT metadata field `num_decimals` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-nfj"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['nfj']` Compare the XPORT metadata field `nfj` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-nfill"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['nfill']` Compare the XPORT metadata field `nfill` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-niform"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['niform']` Compare the XPORT metadata field `niform` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-nifl"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['nifl']` Compare the XPORT metadata field `nifl` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-nifd"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['nifd']` Compare the XPORT metadata field `nifd` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-fields-key-npos"></a>`pandas.io.sas.sas_xport.XportReader.fields[key]['npos']` Compare the XPORT metadata field `npos` with the input record. Check padding, decoding and missing values.

<a id="section-pandas-io-sas-sas-xport-xportreader-file-info"></a>

## [`pandas.io.sas.sas_xport.XportReader.file_info`](../objects/io.sas.sas_xport/XportReader.md#io-sas-sas-xport-xportreader-file-info)

- [ ] <a id="io-sas-sas-xport-xportreader-file-info-prefix"></a>`pandas.io.sas.sas_xport.XportReader.file_info['prefix']` Compare the XPORT metadata field `prefix` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-file-info-version"></a>`pandas.io.sas.sas_xport.XportReader.file_info['version']` Compare the XPORT metadata field `version` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-file-info-os"></a>`pandas.io.sas.sas_xport.XportReader.file_info['OS']` Compare the XPORT metadata field `OS` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-file-info-created"></a>`pandas.io.sas.sas_xport.XportReader.file_info['created']` Compare the XPORT metadata field `created` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-file-info-modified"></a>`pandas.io.sas.sas_xport.XportReader.file_info['modified']` Compare the XPORT metadata field `modified` with the input record. Check padding, decoding and missing values.

<a id="section-pandas-io-sas-sas-xport-xportreader-member-info"></a>

## [`pandas.io.sas.sas_xport.XportReader.member_info`](../objects/io.sas.sas_xport/XportReader.md#io-sas-sas-xport-xportreader-member-info)

- [ ] <a id="io-sas-sas-xport-xportreader-member-info-prefix"></a>`pandas.io.sas.sas_xport.XportReader.member_info['prefix']` Compare the XPORT metadata field `prefix` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-member-info-set-name"></a>`pandas.io.sas.sas_xport.XportReader.member_info['set_name']` Compare the XPORT metadata field `set_name` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-member-info-sasdata"></a>`pandas.io.sas.sas_xport.XportReader.member_info['sasdata']` Compare the XPORT metadata field `sasdata` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-member-info-version"></a>`pandas.io.sas.sas_xport.XportReader.member_info['version']` Compare the XPORT metadata field `version` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-member-info-os"></a>`pandas.io.sas.sas_xport.XportReader.member_info['OS']` Compare the XPORT metadata field `OS` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-member-info-created"></a>`pandas.io.sas.sas_xport.XportReader.member_info['created']` Compare the XPORT metadata field `created` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-member-info-modified"></a>`pandas.io.sas.sas_xport.XportReader.member_info['modified']` Compare the XPORT metadata field `modified` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-member-info-label"></a>`pandas.io.sas.sas_xport.XportReader.member_info['label']` Compare the XPORT metadata field `label` with the input record. Check padding, decoding and missing values.
- [ ] <a id="io-sas-sas-xport-xportreader-member-info-type"></a>`pandas.io.sas.sas_xport.XportReader.member_info['type']` Compare the XPORT metadata field `type` with the input record. Check padding, decoding and missing values.

<a id="section-pandas-qcut"></a>

## [`pandas.qcut`](../reference/general_functions.md#qcut)

- [ ] <a id="qcut-retbins-true-0"></a>`pandas.qcut(retbins=True)[0]` Check `out` against the input and the companion fields. Compare empirical quantiles with returned edges. Exercise tied cuts, duplicate removal and the lowest observation.
- [ ] <a id="qcut-retbins-true-1"></a>`pandas.qcut(retbins=True)[1]` Check `bins` against the input and the companion fields. Compare empirical quantiles with returned edges. Exercise tied cuts, duplicate removal and the lowest observation.

<a id="section-pandas-read-csv"></a>

## [`pandas.read_csv`](../reference/io.md#read-csv)

- [ ] <a id="read-csv-chunksize"></a>`pandas.read_csv(chunksize=...)` Check the result type and the return on omission. Vary quoting, delimiters, embedded newlines and missing tokens. Compare engines and concatenate chunks before checking values, dtypes and row numbers. [`pandas.io.parsers.TextFileReader`](../reference/io.md#io-parsers-textfilereader)

<a id="section-pandas-read-excel"></a>

## [`pandas.read_excel`](../reference/io.md#read-excel)

- [ ] <a id="read-excel-sheet-name-none"></a>`pandas.read_excel(sheet_name=None)` Check the mapping value type and the return on omission. Compare name and position selection, multi-sheet output, blank cells, formulas, date systems and merged headers. [`pandas.DataFrame`](../reference/frame.md#dataframe)

<a id="section-pandas-read-fwf"></a>

## [`pandas.read_fwf`](../reference/io.md#read-fwf)

- [ ] <a id="read-fwf-chunksize"></a>`pandas.read_fwf(chunksize=...)` Check the result type and the return on omission. Place adjacent fields at their exact character boundaries. Compare explicit widths, inferred columns and short final rows. [`pandas.io.parsers.TextFileReader`](../reference/io.md#io-parsers-textfilereader)

<a id="section-pandas-read-hdf"></a>

## [`pandas.read_hdf`](../reference/io.md#read-hdf)

- [ ] <a id="read-hdf-chunksize"></a>`pandas.read_hdf(chunksize=...)` Check the result type and the return on omission. Compare fixed and table layouts, key selection, filters, compression and index metadata on a local store. [`pandas.io.pytables.TableIterator`](../modules/pandas.io.pytables.md#io-pytables-tableiterator)

<a id="section-pandas-read-json"></a>

## [`pandas.read_json`](../reference/io.md#read-json)

- [ ] <a id="read-json-chunksize"></a>`pandas.read_json(chunksize=...)` Check the result type and the return on omission. Exercise each orientation with row labels, ISO timestamps and nullable columns. Check line-delimited and chunked input separately. [`pandas.api.typing.JsonReader`](../reference/io.md#api-typing-jsonreader)

<a id="section-pandas-read-sas"></a>

## [`pandas.read_sas`](../reference/io.md#read-sas)

- [ ] <a id="read-sas-chunksize"></a>`pandas.read_sas(chunksize=...)` Check the result type and the return on omission. Compare character decoding, date offsets, user-defined missing values and chunk offsets with the source records. [`pandas.api.typing.SASReader`](../modules/pandas.api.typing.md#api-typing-sasreader)
- [ ] <a id="read-sas-format-sas7bdat-iterator-true"></a>`pandas.read_sas(format='sas7bdat', iterator=True)` Compare the reader returned by an explicit format with filename inference. Check chunk boundaries, the final partial read and closure on early exit. [`pandas.io.sas.sas7bdat.SAS7BDATReader`](../modules/pandas.io.sas.sas7bdat.md#io-sas-sas7bdat-sas7bdatreader)
- [ ] <a id="read-sas-format-sas7bdat-chunksize"></a>`pandas.read_sas(format='sas7bdat', chunksize=...)` Compare the reader returned by an explicit format with filename inference. Check chunk boundaries, the final partial read and closure on early exit. [`pandas.io.sas.sas7bdat.SAS7BDATReader`](../modules/pandas.io.sas.sas7bdat.md#io-sas-sas7bdat-sas7bdatreader)
- [ ] <a id="read-sas-format-xport-iterator-true"></a>`pandas.read_sas(format='xport', iterator=True)` Compare the reader returned by an explicit format with filename inference. Check chunk boundaries, the final partial read and closure on early exit. [`pandas.io.sas.sas_xport.XportReader`](../modules/pandas.io.sas.sas_xport.md#io-sas-sas-xport-xportreader)
- [ ] <a id="read-sas-format-xport-chunksize"></a>`pandas.read_sas(format='xport', chunksize=...)` Compare the reader returned by an explicit format with filename inference. Check chunk boundaries, the final partial read and closure on early exit. [`pandas.io.sas.sas_xport.XportReader`](../modules/pandas.io.sas.sas_xport.md#io-sas-sas-xport-xportreader)

<a id="section-pandas-read-sql"></a>

## [`pandas.read_sql`](../reference/io.md#read-sql)

- [ ] <a id="read-sql-chunksize"></a>`pandas.read_sql(chunksize=...)` Check the iterator element type and the return on omission. Compare an ordered query with direct cursor results. Verify parameter binding, nullable integers, dates and chunk boundaries. [`pandas.DataFrame`](../reference/frame.md#dataframe)

<a id="section-pandas-read-sql-query"></a>

## [`pandas.read_sql_query`](../reference/io.md#read-sql-query)

- [ ] <a id="read-sql-query-chunksize"></a>`pandas.read_sql_query(chunksize=...)` Check the iterator element type and the return on omission. Compare an ordered query with direct cursor results. Verify parameter binding, nullable integers, dates and chunk boundaries. [`pandas.DataFrame`](../reference/frame.md#dataframe)

<a id="section-pandas-read-sql-table"></a>

## [`pandas.read_sql_table`](../reference/io.md#read-sql-table)

- [ ] <a id="read-sql-table-chunksize"></a>`pandas.read_sql_table(chunksize=...)` Check the iterator element type and the return on omission. Compare an ordered query with direct cursor results. Verify parameter binding, nullable integers, dates and chunk boundaries. [`pandas.DataFrame`](../reference/frame.md#dataframe)

<a id="section-pandas-read-stata"></a>

## [`pandas.read_stata`](../reference/io.md#read-stata)

- [ ] <a id="read-stata-chunksize"></a>`pandas.read_stata(chunksize=...)` Check the result type and the return on omission. Round trip labels, extended missing codes, time units and strings across supported Stata formats. [`pandas.io.stata.StataReader`](../modules/pandas.io.stata.md#io-stata-statareader)

<a id="section-pandas-read-table"></a>

## [`pandas.read_table`](../reference/io.md#read-table)

- [ ] <a id="read-table-chunksize"></a>`pandas.read_table(chunksize=...)` Check the result type and the return on omission. Vary quoting, delimiters, embedded newlines and missing tokens. Compare engines and concatenate chunks before checking values, dtypes and row numbers. [`pandas.io.parsers.TextFileReader`](../reference/io.md#io-parsers-textfilereader)
