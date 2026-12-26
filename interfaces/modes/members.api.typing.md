# Parameter choices for Other members in api.typing

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[api.typing.DataFrameGroupBy](#section-pandas-api-typing-dataframegroupby) · [api.typing.Expanding](#section-pandas-api-typing-expanding) · [api.typing.ExpandingGroupBy](#section-pandas-api-typing-expandinggroupby) · [api.typing.ExponentialMovingWindow](#section-pandas-api-typing-exponentialmovingwindow) · [api.typing.Resampler](#section-pandas-api-typing-resampler) · [api.typing.Rolling](#section-pandas-api-typing-rolling) · [api.typing.RollingGroupBy](#section-pandas-api-typing-rollinggroupby) · [api.typing.SeriesGroupBy](#section-pandas-api-typing-seriesgroupby) · [api.typing.StataReader](#section-pandas-api-typing-statareader) · [api.typing.TimeGrouper](#section-pandas-api-typing-timegrouper) · [api.typing.Window](#section-pandas-api-typing-window)

<a id="section-pandas-api-typing-dataframegroupby"></a>

## [`pandas.api.typing.DataFrameGroupBy`](../../modules/pandas.api.typing.md#api-typing-dataframegroupby)

- [ ] <a id="api-typing-dataframegroupby-as-index-false"></a>`pandas.api.typing.DataFrameGroupBy(as_index=False)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default
- [ ] <a id="api-typing-dataframegroupby-as-index-true"></a>`pandas.api.typing.DataFrameGroupBy(as_index=True)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default
- [ ] <a id="api-typing-dataframegroupby-dropna-false"></a>`pandas.api.typing.DataFrameGroupBy(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="api-typing-dataframegroupby-dropna-true"></a>`pandas.api.typing.DataFrameGroupBy(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="api-typing-dataframegroupby-group-keys-false"></a>`pandas.api.typing.DataFrameGroupBy(group_keys=False)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default
- [ ] <a id="api-typing-dataframegroupby-group-keys-true"></a>`pandas.api.typing.DataFrameGroupBy(group_keys=True)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default
- [ ] <a id="api-typing-dataframegroupby-observed-false"></a>`pandas.api.typing.DataFrameGroupBy(observed=False)` Include unused categories and missing keys. Check which combinations occur, in what order and with which reduction identity. annotation, boolean default
- [ ] <a id="api-typing-dataframegroupby-observed-true"></a>`pandas.api.typing.DataFrameGroupBy(observed=True)` Include unused categories and missing keys. Check which combinations occur, in what order and with which reduction identity. annotation, boolean default
- [ ] <a id="api-typing-dataframegroupby-sort-false"></a>`pandas.api.typing.DataFrameGroupBy(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="api-typing-dataframegroupby-sort-true"></a>`pandas.api.typing.DataFrameGroupBy(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-api-typing-expanding"></a>

## [`pandas.api.typing.Expanding`](../../modules/pandas.api.typing.md#api-typing-expanding)

- [ ] <a id="api-typing-expanding-method-single"></a>`pandas.api.typing.Expanding(method='single')` Enumerate valid prefix values and check that accumulation starts over at each group boundary. Vary minimum counts. docstring
- [ ] <a id="api-typing-expanding-method-table"></a>`pandas.api.typing.Expanding(method='table')` Enumerate valid prefix values and check that accumulation starts over at each group boundary. Vary minimum counts. docstring

<a id="section-pandas-api-typing-expandinggroupby"></a>

## [`pandas.api.typing.ExpandingGroupBy`](../../modules/pandas.api.typing.md#api-typing-expandinggroupby)

- [ ] <a id="api-typing-expandinggroupby-as-index-false"></a>`pandas.api.typing.ExpandingGroupBy(_as_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-as-index-true"></a>`pandas.api.typing.ExpandingGroupBy(_as_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-api-typing-exponentialmovingwindow"></a>

## [`pandas.api.typing.ExponentialMovingWindow`](../../modules/pandas.api.typing.md#api-typing-exponentialmovingwindow)

- [ ] <a id="api-typing-exponentialmovingwindow-adjust-false"></a>`pandas.api.typing.ExponentialMovingWindow(adjust=False)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindow-adjust-true"></a>`pandas.api.typing.ExponentialMovingWindow(adjust=True)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindow-ignore-na-false"></a>`pandas.api.typing.ExponentialMovingWindow(ignore_na=False)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindow-ignore-na-true"></a>`pandas.api.typing.ExponentialMovingWindow(ignore_na=True)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindow-method-single"></a>`pandas.api.typing.ExponentialMovingWindow(method='single')` Calculate decay weights for irregular observations. Compare initialization, missing values and group resets with a direct weighted sum. docstring
- [ ] <a id="api-typing-exponentialmovingwindow-method-table"></a>`pandas.api.typing.ExponentialMovingWindow(method='table')` Calculate decay weights for irregular observations. Compare initialization, missing values and group resets with a direct weighted sum. docstring

<a id="section-pandas-api-typing-resampler"></a>

## [`pandas.api.typing.Resampler`](../../modules/pandas.api.typing.md#api-typing-resampler)

- [ ] <a id="api-typing-resampler-group-keys-false"></a>`pandas.api.typing.Resampler(group_keys=False)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default
- [ ] <a id="api-typing-resampler-group-keys-true"></a>`pandas.api.typing.Resampler(group_keys=True)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default
- [ ] <a id="api-typing-resampler-include-groups-false"></a>`pandas.api.typing.Resampler(include_groups=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-resampler-include-groups-true"></a>`pandas.api.typing.Resampler(include_groups=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-api-typing-rolling"></a>

## [`pandas.api.typing.Rolling`](../../modules/pandas.api.typing.md#api-typing-rolling)

- [ ] <a id="api-typing-rolling-center-false"></a>`pandas.api.typing.Rolling(center=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-rolling-center-true"></a>`pandas.api.typing.Rolling(center=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-rolling-method-single"></a>`pandas.api.typing.Rolling(method='single')` Build through rolling and list the rows in each window. Verify group boundaries, index labels, minimum counts and custom bounds. docstring
- [ ] <a id="api-typing-rolling-method-table"></a>`pandas.api.typing.Rolling(method='table')` Build through rolling and list the rows in each window. Verify group boundaries, index labels, minimum counts and custom bounds. docstring

<a id="section-pandas-api-typing-rollinggroupby"></a>

## [`pandas.api.typing.RollingGroupBy`](../../modules/pandas.api.typing.md#api-typing-rollinggroupby)

- [ ] <a id="api-typing-rollinggroupby-as-index-false"></a>`pandas.api.typing.RollingGroupBy(_as_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-as-index-true"></a>`pandas.api.typing.RollingGroupBy(_as_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-api-typing-seriesgroupby"></a>

## [`pandas.api.typing.SeriesGroupBy`](../../modules/pandas.api.typing.md#api-typing-seriesgroupby)

- [ ] <a id="api-typing-seriesgroupby-as-index-false"></a>`pandas.api.typing.SeriesGroupBy(as_index=False)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default
- [ ] <a id="api-typing-seriesgroupby-as-index-true"></a>`pandas.api.typing.SeriesGroupBy(as_index=True)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default
- [ ] <a id="api-typing-seriesgroupby-dropna-false"></a>`pandas.api.typing.SeriesGroupBy(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="api-typing-seriesgroupby-dropna-true"></a>`pandas.api.typing.SeriesGroupBy(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="api-typing-seriesgroupby-group-keys-false"></a>`pandas.api.typing.SeriesGroupBy(group_keys=False)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default
- [ ] <a id="api-typing-seriesgroupby-group-keys-true"></a>`pandas.api.typing.SeriesGroupBy(group_keys=True)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default
- [ ] <a id="api-typing-seriesgroupby-observed-false"></a>`pandas.api.typing.SeriesGroupBy(observed=False)` Include unused categories and missing keys. Check which combinations occur, in what order and with which reduction identity. annotation, boolean default
- [ ] <a id="api-typing-seriesgroupby-observed-true"></a>`pandas.api.typing.SeriesGroupBy(observed=True)` Include unused categories and missing keys. Check which combinations occur, in what order and with which reduction identity. annotation, boolean default
- [ ] <a id="api-typing-seriesgroupby-sort-false"></a>`pandas.api.typing.SeriesGroupBy(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="api-typing-seriesgroupby-sort-true"></a>`pandas.api.typing.SeriesGroupBy(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-api-typing-statareader"></a>

## [`pandas.api.typing.StataReader`](../../modules/pandas.api.typing.md#api-typing-statareader)

- [ ] <a id="api-typing-statareader-compression-bz2"></a>`pandas.api.typing.StataReader(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="api-typing-statareader-compression-gzip"></a>`pandas.api.typing.StataReader(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="api-typing-statareader-compression-infer"></a>`pandas.api.typing.StataReader(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="api-typing-statareader-compression-tar"></a>`pandas.api.typing.StataReader(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="api-typing-statareader-compression-xz"></a>`pandas.api.typing.StataReader(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="api-typing-statareader-compression-zip"></a>`pandas.api.typing.StataReader(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="api-typing-statareader-compression-zstd"></a>`pandas.api.typing.StataReader(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="api-typing-statareader-convert-categoricals-false"></a>`pandas.api.typing.StataReader(convert_categoricals=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-statareader-convert-categoricals-true"></a>`pandas.api.typing.StataReader(convert_categoricals=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-statareader-convert-dates-false"></a>`pandas.api.typing.StataReader(convert_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-statareader-convert-dates-true"></a>`pandas.api.typing.StataReader(convert_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-statareader-convert-missing-false"></a>`pandas.api.typing.StataReader(convert_missing=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-statareader-convert-missing-true"></a>`pandas.api.typing.StataReader(convert_missing=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-statareader-order-categoricals-false"></a>`pandas.api.typing.StataReader(order_categoricals=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-statareader-order-categoricals-true"></a>`pandas.api.typing.StataReader(order_categoricals=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-statareader-preserve-dtypes-false"></a>`pandas.api.typing.StataReader(preserve_dtypes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-statareader-preserve-dtypes-true"></a>`pandas.api.typing.StataReader(preserve_dtypes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-api-typing-timegrouper"></a>

## [`pandas.api.typing.TimeGrouper`](../../modules/pandas.api.typing.md#api-typing-timegrouper)

- [ ] <a id="api-typing-timegrouper-closed-left"></a>`pandas.api.typing.TimeGrouper(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-timegrouper-closed-right"></a>`pandas.api.typing.TimeGrouper(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-timegrouper-closed-none"></a>`pandas.api.typing.TimeGrouper(closed=None)` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-timegrouper-convention-e"></a>`pandas.api.typing.TimeGrouper(convention='e')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-timegrouper-convention-end"></a>`pandas.api.typing.TimeGrouper(convention='end')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-timegrouper-convention-s"></a>`pandas.api.typing.TimeGrouper(convention='s')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-timegrouper-convention-start"></a>`pandas.api.typing.TimeGrouper(convention='start')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-timegrouper-convention-none"></a>`pandas.api.typing.TimeGrouper(convention=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-timegrouper-group-keys-false"></a>`pandas.api.typing.TimeGrouper(group_keys=False)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default
- [ ] <a id="api-typing-timegrouper-group-keys-true"></a>`pandas.api.typing.TimeGrouper(group_keys=True)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default
- [ ] <a id="api-typing-timegrouper-label-left"></a>`pandas.api.typing.TimeGrouper(label='left')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-timegrouper-label-right"></a>`pandas.api.typing.TimeGrouper(label='right')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-timegrouper-label-none"></a>`pandas.api.typing.TimeGrouper(label=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-timegrouper-origin-end"></a>`pandas.api.typing.TimeGrouper(origin='end')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-timegrouper-origin-end-day"></a>`pandas.api.typing.TimeGrouper(origin='end_day')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-timegrouper-origin-epoch"></a>`pandas.api.typing.TimeGrouper(origin='epoch')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-timegrouper-origin-start"></a>`pandas.api.typing.TimeGrouper(origin='start')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-timegrouper-origin-start-day"></a>`pandas.api.typing.TimeGrouper(origin='start_day')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-api-typing-window"></a>

## [`pandas.api.typing.Window`](../../modules/pandas.api.typing.md#api-typing-window)

- [ ] <a id="api-typing-window-center-false"></a>`pandas.api.typing.Window(center=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-window-center-true"></a>`pandas.api.typing.Window(center=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-window-method-single"></a>`pandas.api.typing.Window(method='single')` Inspect the window weights given to the weighted rolling calculation. Compare normalization and boundary handling with a direct calculation. docstring
- [ ] <a id="api-typing-window-method-table"></a>`pandas.api.typing.Window(method='table')` Inspect the window weights given to the weighted rolling calculation. Compare normalization and boundary handling with a direct calculation. docstring
