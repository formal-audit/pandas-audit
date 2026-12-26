# Parameter choices for GroupBy

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

<a id="section-pandas-grouper"></a>

## [`pandas.Grouper`](../../reference/groupby.md#grouper)

- [ ] <a id="grouper-closed-left"></a>`pandas.Grouper(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. docstring, provider annotation
- [ ] <a id="grouper-closed-right"></a>`pandas.Grouper(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. docstring, provider annotation
- [ ] <a id="grouper-closed-none"></a>`pandas.Grouper(closed=None)` Place observations on each endpoint, just inside, just outside and in a zero-width interval. provider annotation
- [ ] <a id="grouper-convention-e"></a>`pandas.Grouper(convention='e')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, provider annotation
- [ ] <a id="grouper-convention-end"></a>`pandas.Grouper(convention='end')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, provider annotation
- [ ] <a id="grouper-convention-s"></a>`pandas.Grouper(convention='s')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, provider annotation
- [ ] <a id="grouper-convention-start"></a>`pandas.Grouper(convention='start')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, provider annotation
- [ ] <a id="grouper-convention-none"></a>`pandas.Grouper(convention=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. provider annotation
- [ ] <a id="grouper-dropna-false"></a>`pandas.Grouper(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. docstring, forwarded default, provider annotation
- [ ] <a id="grouper-dropna-true"></a>`pandas.Grouper(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. docstring, forwarded default, provider annotation
- [ ] <a id="grouper-group-keys-false"></a>`pandas.Grouper(group_keys=False)` Compare key placement, index levels, names and row alignment after grouping. forwarded default, provider annotation
- [ ] <a id="grouper-group-keys-true"></a>`pandas.Grouper(group_keys=True)` Compare key placement, index levels, names and row alignment after grouping. forwarded default, provider annotation
- [ ] <a id="grouper-label-left"></a>`pandas.Grouper(label='left')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, provider annotation
- [ ] <a id="grouper-label-right"></a>`pandas.Grouper(label='right')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, provider annotation
- [ ] <a id="grouper-label-none"></a>`pandas.Grouper(label=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. provider annotation
- [ ] <a id="grouper-origin-end"></a>`pandas.Grouper(origin='end')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. provider annotation
- [ ] <a id="grouper-origin-end-day"></a>`pandas.Grouper(origin='end_day')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. provider annotation
- [ ] <a id="grouper-origin-epoch"></a>`pandas.Grouper(origin='epoch')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. provider annotation
- [ ] <a id="grouper-origin-start"></a>`pandas.Grouper(origin='start')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. provider annotation
- [ ] <a id="grouper-origin-start-day"></a>`pandas.Grouper(origin='start_day')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. provider annotation
- [ ] <a id="grouper-sort-false"></a>`pandas.Grouper(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. docstring, forwarded default, provider annotation
- [ ] <a id="grouper-sort-true"></a>`pandas.Grouper(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. docstring, forwarded default, provider annotation

<a id="section-pandas-api-typing-dataframegroupby-agg"></a>

## [`pandas.api.typing.DataFrameGroupBy.agg`](../../reference/groupby.md#api-typing-dataframegroupby-agg)

- [ ] <a id="api-typing-dataframegroupby-agg-engine-cython"></a>`pandas.api.typing.DataFrameGroupBy.agg(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list
- [ ] <a id="api-typing-dataframegroupby-agg-engine-numba"></a>`pandas.api.typing.DataFrameGroupBy.agg(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list

<a id="section-pandas-api-typing-dataframegroupby-aggregate"></a>

## [`pandas.api.typing.DataFrameGroupBy.aggregate`](../../reference/groupby.md#api-typing-dataframegroupby-aggregate)

- [ ] <a id="api-typing-dataframegroupby-aggregate-engine-cython"></a>`pandas.api.typing.DataFrameGroupBy.aggregate(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list
- [ ] <a id="api-typing-dataframegroupby-aggregate-engine-numba"></a>`pandas.api.typing.DataFrameGroupBy.aggregate(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list

<a id="section-pandas-api-typing-dataframegroupby-all"></a>

## [`pandas.api.typing.DataFrameGroupBy.all`](../../reference/groupby.md#api-typing-dataframegroupby-all)

- [ ] <a id="api-typing-dataframegroupby-all-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.all(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-all-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.all(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-any"></a>

## [`pandas.api.typing.DataFrameGroupBy.any`](../../reference/groupby.md#api-typing-dataframegroupby-any)

- [ ] <a id="api-typing-dataframegroupby-any-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.any(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-any-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.any(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-apply"></a>

## [`pandas.api.typing.DataFrameGroupBy.apply`](../../reference/groupby.md#api-typing-dataframegroupby-apply)

- [ ] <a id="api-typing-dataframegroupby-apply-include-groups-false"></a>`pandas.api.typing.DataFrameGroupBy.apply(include_groups=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-apply-include-groups-true"></a>`pandas.api.typing.DataFrameGroupBy.apply(include_groups=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-boxplot"></a>

## [`pandas.api.typing.DataFrameGroupBy.boxplot`](../../reference/groupby.md#api-typing-dataframegroupby-boxplot)

- [ ] <a id="api-typing-dataframegroupby-boxplot-grid-false"></a>`pandas.api.typing.DataFrameGroupBy.boxplot(grid=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-boxplot-grid-true"></a>`pandas.api.typing.DataFrameGroupBy.boxplot(grid=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-boxplot-sharex-false"></a>`pandas.api.typing.DataFrameGroupBy.boxplot(sharex=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-boxplot-sharex-true"></a>`pandas.api.typing.DataFrameGroupBy.boxplot(sharex=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-boxplot-sharey-false"></a>`pandas.api.typing.DataFrameGroupBy.boxplot(sharey=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-boxplot-sharey-true"></a>`pandas.api.typing.DataFrameGroupBy.boxplot(sharey=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-boxplot-subplots-false"></a>`pandas.api.typing.DataFrameGroupBy.boxplot(subplots=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-boxplot-subplots-true"></a>`pandas.api.typing.DataFrameGroupBy.boxplot(subplots=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-corr"></a>

## [`pandas.api.typing.DataFrameGroupBy.corr`](../../reference/groupby.md#api-typing-dataframegroupby-corr)

- [ ] <a id="api-typing-dataframegroupby-corr-method-kendall"></a>`pandas.api.typing.DataFrameGroupBy.corr(method='kendall')` Compute each group separately, including an empty category. Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. docstring, manual
- [ ] <a id="api-typing-dataframegroupby-corr-method-pearson"></a>`pandas.api.typing.DataFrameGroupBy.corr(method='pearson')` Compute each group separately, including an empty category. Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. docstring, manual
- [ ] <a id="api-typing-dataframegroupby-corr-method-spearman"></a>`pandas.api.typing.DataFrameGroupBy.corr(method='spearman')` Compute each group separately, including an empty category. Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. docstring, manual
- [ ] <a id="api-typing-dataframegroupby-corr-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.corr(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-corr-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.corr(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-corrwith"></a>

## [`pandas.api.typing.DataFrameGroupBy.corrwith`](../../reference/groupby.md#api-typing-dataframegroupby-corrwith)

- [ ] <a id="api-typing-dataframegroupby-corrwith-drop-false"></a>`pandas.api.typing.DataFrameGroupBy.corrwith(drop=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-corrwith-drop-true"></a>`pandas.api.typing.DataFrameGroupBy.corrwith(drop=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-corrwith-method-kendall"></a>`pandas.api.typing.DataFrameGroupBy.corrwith(method='kendall')` Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-corrwith-method-pearson"></a>`pandas.api.typing.DataFrameGroupBy.corrwith(method='pearson')` Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-corrwith-method-spearman"></a>`pandas.api.typing.DataFrameGroupBy.corrwith(method='spearman')` Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-corrwith-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.corrwith(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-corrwith-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.corrwith(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-cov"></a>

## [`pandas.api.typing.DataFrameGroupBy.cov`](../../reference/groupby.md#api-typing-dataframegroupby-cov)

- [ ] <a id="api-typing-dataframegroupby-cov-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.cov(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-cov-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.cov(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-cumcount"></a>

## [`pandas.api.typing.DataFrameGroupBy.cumcount`](../../reference/groupby.md#api-typing-dataframegroupby-cumcount)

- [ ] <a id="api-typing-dataframegroupby-cumcount-ascending-false"></a>`pandas.api.typing.DataFrameGroupBy.cumcount(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-cumcount-ascending-true"></a>`pandas.api.typing.DataFrameGroupBy.cumcount(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-cummax"></a>

## [`pandas.api.typing.DataFrameGroupBy.cummax`](../../reference/groupby.md#api-typing-dataframegroupby-cummax)

- [ ] <a id="api-typing-dataframegroupby-cummax-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.cummax(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-cummax-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.cummax(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-cummax-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.cummax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-cummax-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.cummax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-cummin"></a>

## [`pandas.api.typing.DataFrameGroupBy.cummin`](../../reference/groupby.md#api-typing-dataframegroupby-cummin)

- [ ] <a id="api-typing-dataframegroupby-cummin-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.cummin(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-cummin-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.cummin(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-cummin-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.cummin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-cummin-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.cummin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-cumprod"></a>

## [`pandas.api.typing.DataFrameGroupBy.cumprod`](../../reference/groupby.md#api-typing-dataframegroupby-cumprod)

- [ ] <a id="api-typing-dataframegroupby-cumprod-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.cumprod(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-cumprod-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.cumprod(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-cumprod-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.cumprod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-cumprod-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.cumprod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-cumsum"></a>

## [`pandas.api.typing.DataFrameGroupBy.cumsum`](../../reference/groupby.md#api-typing-dataframegroupby-cumsum)

- [ ] <a id="api-typing-dataframegroupby-cumsum-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.cumsum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-cumsum-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.cumsum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-cumsum-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.cumsum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-cumsum-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.cumsum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-describe"></a>

## [`pandas.api.typing.DataFrameGroupBy.describe`](../../reference/groupby.md#api-typing-dataframegroupby-describe)

- [ ] <a id="api-typing-dataframegroupby-describe-include-all"></a>`pandas.api.typing.DataFrameGroupBy.describe(include='all')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list

<a id="section-pandas-api-typing-dataframegroupby-ewm"></a>

## [`pandas.api.typing.DataFrameGroupBy.ewm`](../../reference/groupby.md#api-typing-dataframegroupby-ewm)

- [ ] <a id="api-typing-dataframegroupby-ewm-adjust-false"></a>`pandas.api.typing.DataFrameGroupBy.ewm(adjust=False)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-ewm-adjust-true"></a>`pandas.api.typing.DataFrameGroupBy.ewm(adjust=True)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-ewm-ignore-na-false"></a>`pandas.api.typing.DataFrameGroupBy.ewm(ignore_na=False)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-ewm-ignore-na-true"></a>`pandas.api.typing.DataFrameGroupBy.ewm(ignore_na=True)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-ewm-method-single"></a>`pandas.api.typing.DataFrameGroupBy.ewm(method='single')` Compute the weights explicitly. Compare adjusted and recursive updates across gaps, irregular times and missing observations. docstring, manual
- [ ] <a id="api-typing-dataframegroupby-ewm-method-table"></a>`pandas.api.typing.DataFrameGroupBy.ewm(method='table')` Compute the weights explicitly. Compare adjusted and recursive updates across gaps, irregular times and missing observations. docstring, manual

<a id="section-pandas-api-typing-dataframegroupby-expanding"></a>

## [`pandas.api.typing.DataFrameGroupBy.expanding`](../../reference/groupby.md#api-typing-dataframegroupby-expanding)

- [ ] <a id="api-typing-dataframegroupby-expanding-method-single"></a>`pandas.api.typing.DataFrameGroupBy.expanding(method='single')` Compare every prefix with a direct calculation over valid entries. Check the first eligible output. docstring, manual
- [ ] <a id="api-typing-dataframegroupby-expanding-method-table"></a>`pandas.api.typing.DataFrameGroupBy.expanding(method='table')` Compare every prefix with a direct calculation over valid entries. Check the first eligible output. docstring, manual

<a id="section-pandas-api-typing-dataframegroupby-filter"></a>

## [`pandas.api.typing.DataFrameGroupBy.filter`](../../reference/groupby.md#api-typing-dataframegroupby-filter)

- [ ] <a id="api-typing-dataframegroupby-filter-dropna-false"></a>`pandas.api.typing.DataFrameGroupBy.filter(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-filter-dropna-true"></a>`pandas.api.typing.DataFrameGroupBy.filter(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-first"></a>

## [`pandas.api.typing.DataFrameGroupBy.first`](../../reference/groupby.md#api-typing-dataframegroupby-first)

- [ ] <a id="api-typing-dataframegroupby-first-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.first(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-first-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.first(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-first-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.first(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-first-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.first(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-hist"></a>

## [`pandas.api.typing.DataFrameGroupBy.hist`](../../reference/groupby.md#api-typing-dataframegroupby-hist)

- [ ] <a id="api-typing-dataframegroupby-hist-grid-false"></a>`pandas.api.typing.DataFrameGroupBy.hist(grid=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-hist-grid-true"></a>`pandas.api.typing.DataFrameGroupBy.hist(grid=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-hist-legend-false"></a>`pandas.api.typing.DataFrameGroupBy.hist(legend=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-hist-legend-true"></a>`pandas.api.typing.DataFrameGroupBy.hist(legend=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-hist-sharex-false"></a>`pandas.api.typing.DataFrameGroupBy.hist(sharex=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-hist-sharex-true"></a>`pandas.api.typing.DataFrameGroupBy.hist(sharex=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-hist-sharey-false"></a>`pandas.api.typing.DataFrameGroupBy.hist(sharey=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-hist-sharey-true"></a>`pandas.api.typing.DataFrameGroupBy.hist(sharey=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-idxmax"></a>

## [`pandas.api.typing.DataFrameGroupBy.idxmax`](../../reference/groupby.md#api-typing-dataframegroupby-idxmax)

- [ ] <a id="api-typing-dataframegroupby-idxmax-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.idxmax(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-idxmax-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.idxmax(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-idxmax-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.idxmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-idxmax-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.idxmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-idxmin"></a>

## [`pandas.api.typing.DataFrameGroupBy.idxmin`](../../reference/groupby.md#api-typing-dataframegroupby-idxmin)

- [ ] <a id="api-typing-dataframegroupby-idxmin-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.idxmin(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-idxmin-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.idxmin(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-idxmin-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.idxmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-idxmin-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.idxmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-kurt"></a>

## [`pandas.api.typing.DataFrameGroupBy.kurt`](../../reference/groupby.md#api-typing-dataframegroupby-kurt)

- [ ] <a id="api-typing-dataframegroupby-kurt-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.kurt(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-kurt-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.kurt(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-kurt-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.kurt(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-kurt-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.kurt(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-last"></a>

## [`pandas.api.typing.DataFrameGroupBy.last`](../../reference/groupby.md#api-typing-dataframegroupby-last)

- [ ] <a id="api-typing-dataframegroupby-last-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.last(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-last-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.last(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-last-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.last(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-last-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.last(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-max"></a>

## [`pandas.api.typing.DataFrameGroupBy.max`](../../reference/groupby.md#api-typing-dataframegroupby-max)

- [ ] <a id="api-typing-dataframegroupby-max-engine-cython"></a>`pandas.api.typing.DataFrameGroupBy.max(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-dataframegroupby-max-engine-numba"></a>`pandas.api.typing.DataFrameGroupBy.max(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-dataframegroupby-max-engine-none"></a>`pandas.api.typing.DataFrameGroupBy.max(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-dataframegroupby-max-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.max(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-max-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.max(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-max-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-max-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-mean"></a>

## [`pandas.api.typing.DataFrameGroupBy.mean`](../../reference/groupby.md#api-typing-dataframegroupby-mean)

- [ ] <a id="api-typing-dataframegroupby-mean-engine-cython"></a>`pandas.api.typing.DataFrameGroupBy.mean(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-dataframegroupby-mean-engine-numba"></a>`pandas.api.typing.DataFrameGroupBy.mean(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-dataframegroupby-mean-engine-none"></a>`pandas.api.typing.DataFrameGroupBy.mean(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-dataframegroupby-mean-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-mean-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-mean-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-mean-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-median"></a>

## [`pandas.api.typing.DataFrameGroupBy.median`](../../reference/groupby.md#api-typing-dataframegroupby-median)

- [ ] <a id="api-typing-dataframegroupby-median-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.median(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-median-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.median(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-median-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-median-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-min"></a>

## [`pandas.api.typing.DataFrameGroupBy.min`](../../reference/groupby.md#api-typing-dataframegroupby-min)

- [ ] <a id="api-typing-dataframegroupby-min-engine-cython"></a>`pandas.api.typing.DataFrameGroupBy.min(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-dataframegroupby-min-engine-numba"></a>`pandas.api.typing.DataFrameGroupBy.min(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-dataframegroupby-min-engine-none"></a>`pandas.api.typing.DataFrameGroupBy.min(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-dataframegroupby-min-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.min(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-min-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.min(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-min-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-min-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-ngroup"></a>

## [`pandas.api.typing.DataFrameGroupBy.ngroup`](../../reference/groupby.md#api-typing-dataframegroupby-ngroup)

- [ ] <a id="api-typing-dataframegroupby-ngroup-ascending-false"></a>`pandas.api.typing.DataFrameGroupBy.ngroup(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-ngroup-ascending-true"></a>`pandas.api.typing.DataFrameGroupBy.ngroup(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-nth"></a>

## [`pandas.api.typing.DataFrameGroupBy.nth`](../../reference/groupby.md#api-typing-dataframegroupby-nth)

- [ ] <a id="api-typing-dataframegroupby-nth-dropna-all"></a>`pandas.api.typing.DataFrameGroupBy.nth(dropna='all')` Count missing keys and values separately. Compare surviving groups, labels and denominators. provider annotation
- [ ] <a id="api-typing-dataframegroupby-nth-dropna-any"></a>`pandas.api.typing.DataFrameGroupBy.nth(dropna='any')` Count missing keys and values separately. Compare surviving groups, labels and denominators. provider annotation
- [ ] <a id="api-typing-dataframegroupby-nth-dropna-none"></a>`pandas.api.typing.DataFrameGroupBy.nth(dropna=None)` Count missing keys and values separately. Compare surviving groups, labels and denominators. provider annotation

<a id="section-pandas-api-typing-dataframegroupby-nunique"></a>

## [`pandas.api.typing.DataFrameGroupBy.nunique`](../../reference/groupby.md#api-typing-dataframegroupby-nunique)

- [ ] <a id="api-typing-dataframegroupby-nunique-dropna-false"></a>`pandas.api.typing.DataFrameGroupBy.nunique(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-nunique-dropna-true"></a>`pandas.api.typing.DataFrameGroupBy.nunique(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-plot"></a>

## [`pandas.api.typing.DataFrameGroupBy.plot`](../../reference/groupby.md#api-typing-dataframegroupby-plot)

- [ ] <a id="api-typing-dataframegroupby-plot-legend-false"></a>`pandas.api.typing.DataFrameGroupBy.plot(legend=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-legend-true"></a>`pandas.api.typing.DataFrameGroupBy.plot(legend=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-loglog-false"></a>`pandas.api.typing.DataFrameGroupBy.plot(loglog=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-loglog-true"></a>`pandas.api.typing.DataFrameGroupBy.plot(loglog=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-logx-false"></a>`pandas.api.typing.DataFrameGroupBy.plot(logx=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-logx-true"></a>`pandas.api.typing.DataFrameGroupBy.plot(logx=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-logy-false"></a>`pandas.api.typing.DataFrameGroupBy.plot(logy=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-logy-true"></a>`pandas.api.typing.DataFrameGroupBy.plot(logy=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-secondary-y-false"></a>`pandas.api.typing.DataFrameGroupBy.plot(secondary_y=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-secondary-y-true"></a>`pandas.api.typing.DataFrameGroupBy.plot(secondary_y=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-sharey-false"></a>`pandas.api.typing.DataFrameGroupBy.plot(sharey=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-sharey-true"></a>`pandas.api.typing.DataFrameGroupBy.plot(sharey=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-subplots-false"></a>`pandas.api.typing.DataFrameGroupBy.plot(subplots=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-subplots-true"></a>`pandas.api.typing.DataFrameGroupBy.plot(subplots=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-table-false"></a>`pandas.api.typing.DataFrameGroupBy.plot(table=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-table-true"></a>`pandas.api.typing.DataFrameGroupBy.plot(table=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-use-index-false"></a>`pandas.api.typing.DataFrameGroupBy.plot(use_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-dataframegroupby-plot-use-index-true"></a>`pandas.api.typing.DataFrameGroupBy.plot(use_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default

<a id="section-pandas-api-typing-dataframegroupby-prod"></a>

## [`pandas.api.typing.DataFrameGroupBy.prod`](../../reference/groupby.md#api-typing-dataframegroupby-prod)

- [ ] <a id="api-typing-dataframegroupby-prod-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.prod(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-prod-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.prod(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-prod-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.prod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-prod-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.prod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-quantile"></a>

## [`pandas.api.typing.DataFrameGroupBy.quantile`](../../reference/groupby.md#api-typing-dataframegroupby-quantile)

- [ ] <a id="api-typing-dataframegroupby-quantile-interpolation-higher"></a>`pandas.api.typing.DataFrameGroupBy.quantile(interpolation='higher')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-quantile-interpolation-linear"></a>`pandas.api.typing.DataFrameGroupBy.quantile(interpolation='linear')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-quantile-interpolation-lower"></a>`pandas.api.typing.DataFrameGroupBy.quantile(interpolation='lower')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-quantile-interpolation-midpoint"></a>`pandas.api.typing.DataFrameGroupBy.quantile(interpolation='midpoint')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-quantile-interpolation-nearest"></a>`pandas.api.typing.DataFrameGroupBy.quantile(interpolation='nearest')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-quantile-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.quantile(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-quantile-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.quantile(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-rank"></a>

## [`pandas.api.typing.DataFrameGroupBy.rank`](../../reference/groupby.md#api-typing-dataframegroupby-rank)

- [ ] <a id="api-typing-dataframegroupby-rank-ascending-false"></a>`pandas.api.typing.DataFrameGroupBy.rank(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-rank-ascending-true"></a>`pandas.api.typing.DataFrameGroupBy.rank(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-rank-method-average"></a>`pandas.api.typing.DataFrameGroupBy.rank(method='average')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-rank-method-dense"></a>`pandas.api.typing.DataFrameGroupBy.rank(method='dense')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-rank-method-first"></a>`pandas.api.typing.DataFrameGroupBy.rank(method='first')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-rank-method-max"></a>`pandas.api.typing.DataFrameGroupBy.rank(method='max')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-rank-method-min"></a>`pandas.api.typing.DataFrameGroupBy.rank(method='min')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-rank-na-option-bottom"></a>`pandas.api.typing.DataFrameGroupBy.rank(na_option='bottom')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-rank-na-option-keep"></a>`pandas.api.typing.DataFrameGroupBy.rank(na_option='keep')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-rank-na-option-top"></a>`pandas.api.typing.DataFrameGroupBy.rank(na_option='top')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-rank-pct-false"></a>`pandas.api.typing.DataFrameGroupBy.rank(pct=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-rank-pct-true"></a>`pandas.api.typing.DataFrameGroupBy.rank(pct=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-resample"></a>

## [`pandas.api.typing.DataFrameGroupBy.resample`](../../reference/groupby.md#api-typing-dataframegroupby-resample)

- [ ] <a id="api-typing-dataframegroupby-resample-closed-left"></a>`pandas.api.typing.DataFrameGroupBy.resample(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-resample-closed-right"></a>`pandas.api.typing.DataFrameGroupBy.resample(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-resample-closed-none"></a>`pandas.api.typing.DataFrameGroupBy.resample(closed=None)` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-dataframegroupby-resample-convention-e"></a>`pandas.api.typing.DataFrameGroupBy.resample(convention='e')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-resample-convention-end"></a>`pandas.api.typing.DataFrameGroupBy.resample(convention='end')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-resample-convention-s"></a>`pandas.api.typing.DataFrameGroupBy.resample(convention='s')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-resample-convention-start"></a>`pandas.api.typing.DataFrameGroupBy.resample(convention='start')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-resample-convention-none"></a>`pandas.api.typing.DataFrameGroupBy.resample(convention=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-dataframegroupby-resample-group-keys-false"></a>`pandas.api.typing.DataFrameGroupBy.resample(group_keys=False)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-resample-group-keys-true"></a>`pandas.api.typing.DataFrameGroupBy.resample(group_keys=True)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-resample-include-groups-false"></a>`pandas.api.typing.DataFrameGroupBy.resample(include_groups=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-resample-include-groups-true"></a>`pandas.api.typing.DataFrameGroupBy.resample(include_groups=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-resample-label-left"></a>`pandas.api.typing.DataFrameGroupBy.resample(label='left')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-resample-label-right"></a>`pandas.api.typing.DataFrameGroupBy.resample(label='right')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-dataframegroupby-resample-label-none"></a>`pandas.api.typing.DataFrameGroupBy.resample(label=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-api-typing-dataframegroupby-rolling"></a>

## [`pandas.api.typing.DataFrameGroupBy.rolling`](../../reference/groupby.md#api-typing-dataframegroupby-rolling)

- [ ] <a id="api-typing-dataframegroupby-rolling-center-false"></a>`pandas.api.typing.DataFrameGroupBy.rolling(center=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-rolling-center-true"></a>`pandas.api.typing.DataFrameGroupBy.rolling(center=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-rolling-closed-both"></a>`pandas.api.typing.DataFrameGroupBy.rolling(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-dataframegroupby-rolling-closed-left"></a>`pandas.api.typing.DataFrameGroupBy.rolling(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-dataframegroupby-rolling-closed-neither"></a>`pandas.api.typing.DataFrameGroupBy.rolling(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-dataframegroupby-rolling-closed-right"></a>`pandas.api.typing.DataFrameGroupBy.rolling(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-dataframegroupby-rolling-closed-none"></a>`pandas.api.typing.DataFrameGroupBy.rolling(closed=None)` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-dataframegroupby-rolling-method-single"></a>`pandas.api.typing.DataFrameGroupBy.rolling(method='single')` Enumerate each window from its bounds. Check closure, centering, step, minimum observations and irregular timestamps. docstring, manual
- [ ] <a id="api-typing-dataframegroupby-rolling-method-table"></a>`pandas.api.typing.DataFrameGroupBy.rolling(method='table')` Enumerate each window from its bounds. Check closure, centering, step, minimum observations and irregular timestamps. docstring, manual

<a id="section-pandas-api-typing-dataframegroupby-sample"></a>

## [`pandas.api.typing.DataFrameGroupBy.sample`](../../reference/groupby.md#api-typing-dataframegroupby-sample)

- [ ] <a id="api-typing-dataframegroupby-sample-replace-false"></a>`pandas.api.typing.DataFrameGroupBy.sample(replace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-sample-replace-true"></a>`pandas.api.typing.DataFrameGroupBy.sample(replace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-sem"></a>

## [`pandas.api.typing.DataFrameGroupBy.sem`](../../reference/groupby.md#api-typing-dataframegroupby-sem)

- [ ] <a id="api-typing-dataframegroupby-sem-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.sem(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-sem-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.sem(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-sem-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.sem(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-sem-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.sem(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-skew"></a>

## [`pandas.api.typing.DataFrameGroupBy.skew`](../../reference/groupby.md#api-typing-dataframegroupby-skew)

- [ ] <a id="api-typing-dataframegroupby-skew-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.skew(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-skew-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.skew(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-skew-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.skew(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-skew-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.skew(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-std"></a>

## [`pandas.api.typing.DataFrameGroupBy.std`](../../reference/groupby.md#api-typing-dataframegroupby-std)

- [ ] <a id="api-typing-dataframegroupby-std-engine-cython"></a>`pandas.api.typing.DataFrameGroupBy.std(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-dataframegroupby-std-engine-numba"></a>`pandas.api.typing.DataFrameGroupBy.std(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-dataframegroupby-std-engine-none"></a>`pandas.api.typing.DataFrameGroupBy.std(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-dataframegroupby-std-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-std-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-std-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-std-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-sum"></a>

## [`pandas.api.typing.DataFrameGroupBy.sum`](../../reference/groupby.md#api-typing-dataframegroupby-sum)

- [ ] <a id="api-typing-dataframegroupby-sum-engine-cython"></a>`pandas.api.typing.DataFrameGroupBy.sum(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-dataframegroupby-sum-engine-numba"></a>`pandas.api.typing.DataFrameGroupBy.sum(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-dataframegroupby-sum-engine-none"></a>`pandas.api.typing.DataFrameGroupBy.sum(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-dataframegroupby-sum-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-sum-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-sum-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.sum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-sum-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.sum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-transform"></a>

## [`pandas.api.typing.DataFrameGroupBy.transform`](../../reference/groupby.md#api-typing-dataframegroupby-transform)

- [ ] <a id="api-typing-dataframegroupby-transform-engine-cython"></a>`pandas.api.typing.DataFrameGroupBy.transform(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list
- [ ] <a id="api-typing-dataframegroupby-transform-engine-numba"></a>`pandas.api.typing.DataFrameGroupBy.transform(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list

<a id="section-pandas-api-typing-dataframegroupby-value-counts"></a>

## [`pandas.api.typing.DataFrameGroupBy.value_counts`](../../reference/groupby.md#api-typing-dataframegroupby-value-counts)

- [ ] <a id="api-typing-dataframegroupby-value-counts-ascending-false"></a>`pandas.api.typing.DataFrameGroupBy.value_counts(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-value-counts-ascending-true"></a>`pandas.api.typing.DataFrameGroupBy.value_counts(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-value-counts-dropna-false"></a>`pandas.api.typing.DataFrameGroupBy.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-value-counts-dropna-true"></a>`pandas.api.typing.DataFrameGroupBy.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-value-counts-normalize-false"></a>`pandas.api.typing.DataFrameGroupBy.value_counts(normalize=False)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-value-counts-normalize-true"></a>`pandas.api.typing.DataFrameGroupBy.value_counts(normalize=True)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-value-counts-sort-false"></a>`pandas.api.typing.DataFrameGroupBy.value_counts(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-value-counts-sort-true"></a>`pandas.api.typing.DataFrameGroupBy.value_counts(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-api-typing-dataframegroupby-var"></a>

## [`pandas.api.typing.DataFrameGroupBy.var`](../../reference/groupby.md#api-typing-dataframegroupby-var)

- [ ] <a id="api-typing-dataframegroupby-var-engine-cython"></a>`pandas.api.typing.DataFrameGroupBy.var(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-dataframegroupby-var-engine-numba"></a>`pandas.api.typing.DataFrameGroupBy.var(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-dataframegroupby-var-engine-none"></a>`pandas.api.typing.DataFrameGroupBy.var(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-dataframegroupby-var-numeric-only-false"></a>`pandas.api.typing.DataFrameGroupBy.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-var-numeric-only-true"></a>`pandas.api.typing.DataFrameGroupBy.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-var-skipna-false"></a>`pandas.api.typing.DataFrameGroupBy.var(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-dataframegroupby-var-skipna-true"></a>`pandas.api.typing.DataFrameGroupBy.var(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-agg"></a>

## [`pandas.api.typing.SeriesGroupBy.agg`](../../reference/groupby.md#api-typing-seriesgroupby-agg)

- [ ] <a id="api-typing-seriesgroupby-agg-engine-cython"></a>`pandas.api.typing.SeriesGroupBy.agg(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list
- [ ] <a id="api-typing-seriesgroupby-agg-engine-numba"></a>`pandas.api.typing.SeriesGroupBy.agg(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list

<a id="section-pandas-api-typing-seriesgroupby-aggregate"></a>

## [`pandas.api.typing.SeriesGroupBy.aggregate`](../../reference/groupby.md#api-typing-seriesgroupby-aggregate)

- [ ] <a id="api-typing-seriesgroupby-aggregate-engine-cython"></a>`pandas.api.typing.SeriesGroupBy.aggregate(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list
- [ ] <a id="api-typing-seriesgroupby-aggregate-engine-numba"></a>`pandas.api.typing.SeriesGroupBy.aggregate(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list

<a id="section-pandas-api-typing-seriesgroupby-all"></a>

## [`pandas.api.typing.SeriesGroupBy.all`](../../reference/groupby.md#api-typing-seriesgroupby-all)

- [ ] <a id="api-typing-seriesgroupby-all-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.all(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-all-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.all(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-any"></a>

## [`pandas.api.typing.SeriesGroupBy.any`](../../reference/groupby.md#api-typing-seriesgroupby-any)

- [ ] <a id="api-typing-seriesgroupby-any-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.any(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-any-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.any(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-corr"></a>

## [`pandas.api.typing.SeriesGroupBy.corr`](../../reference/groupby.md#api-typing-seriesgroupby-corr)

- [ ] <a id="api-typing-seriesgroupby-corr-method-kendall"></a>`pandas.api.typing.SeriesGroupBy.corr(method='kendall')` Compute each group separately, including an empty category. Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-corr-method-pearson"></a>`pandas.api.typing.SeriesGroupBy.corr(method='pearson')` Compute each group separately, including an empty category. Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-corr-method-spearman"></a>`pandas.api.typing.SeriesGroupBy.corr(method='spearman')` Compute each group separately, including an empty category. Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual

<a id="section-pandas-api-typing-seriesgroupby-cumcount"></a>

## [`pandas.api.typing.SeriesGroupBy.cumcount`](../../reference/groupby.md#api-typing-seriesgroupby-cumcount)

- [ ] <a id="api-typing-seriesgroupby-cumcount-ascending-false"></a>`pandas.api.typing.SeriesGroupBy.cumcount(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-cumcount-ascending-true"></a>`pandas.api.typing.SeriesGroupBy.cumcount(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-cummax"></a>

## [`pandas.api.typing.SeriesGroupBy.cummax`](../../reference/groupby.md#api-typing-seriesgroupby-cummax)

- [ ] <a id="api-typing-seriesgroupby-cummax-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.cummax(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-cummax-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.cummax(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-cummax-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.cummax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-cummax-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.cummax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-cummin"></a>

## [`pandas.api.typing.SeriesGroupBy.cummin`](../../reference/groupby.md#api-typing-seriesgroupby-cummin)

- [ ] <a id="api-typing-seriesgroupby-cummin-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.cummin(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-cummin-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.cummin(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-cummin-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.cummin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-cummin-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.cummin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-cumprod"></a>

## [`pandas.api.typing.SeriesGroupBy.cumprod`](../../reference/groupby.md#api-typing-seriesgroupby-cumprod)

- [ ] <a id="api-typing-seriesgroupby-cumprod-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.cumprod(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-cumprod-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.cumprod(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-cumprod-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.cumprod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-cumprod-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.cumprod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-cumsum"></a>

## [`pandas.api.typing.SeriesGroupBy.cumsum`](../../reference/groupby.md#api-typing-seriesgroupby-cumsum)

- [ ] <a id="api-typing-seriesgroupby-cumsum-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.cumsum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-cumsum-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.cumsum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-cumsum-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.cumsum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-cumsum-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.cumsum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-ewm"></a>

## [`pandas.api.typing.SeriesGroupBy.ewm`](../../reference/groupby.md#api-typing-seriesgroupby-ewm)

- [ ] <a id="api-typing-seriesgroupby-ewm-adjust-false"></a>`pandas.api.typing.SeriesGroupBy.ewm(adjust=False)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-ewm-adjust-true"></a>`pandas.api.typing.SeriesGroupBy.ewm(adjust=True)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-ewm-ignore-na-false"></a>`pandas.api.typing.SeriesGroupBy.ewm(ignore_na=False)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-ewm-ignore-na-true"></a>`pandas.api.typing.SeriesGroupBy.ewm(ignore_na=True)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-ewm-method-single"></a>`pandas.api.typing.SeriesGroupBy.ewm(method='single')` Compute the weights explicitly. Compare adjusted and recursive updates across gaps, irregular times and missing observations. docstring, manual
- [ ] <a id="api-typing-seriesgroupby-ewm-method-table"></a>`pandas.api.typing.SeriesGroupBy.ewm(method='table')` Compute the weights explicitly. Compare adjusted and recursive updates across gaps, irregular times and missing observations. docstring, manual

<a id="section-pandas-api-typing-seriesgroupby-expanding"></a>

## [`pandas.api.typing.SeriesGroupBy.expanding`](../../reference/groupby.md#api-typing-seriesgroupby-expanding)

- [ ] <a id="api-typing-seriesgroupby-expanding-method-single"></a>`pandas.api.typing.SeriesGroupBy.expanding(method='single')` Compare every prefix with a direct calculation over valid entries. Check the first eligible output. docstring, manual
- [ ] <a id="api-typing-seriesgroupby-expanding-method-table"></a>`pandas.api.typing.SeriesGroupBy.expanding(method='table')` Compare every prefix with a direct calculation over valid entries. Check the first eligible output. docstring, manual

<a id="section-pandas-api-typing-seriesgroupby-filter"></a>

## [`pandas.api.typing.SeriesGroupBy.filter`](../../reference/groupby.md#api-typing-seriesgroupby-filter)

- [ ] <a id="api-typing-seriesgroupby-filter-dropna-false"></a>`pandas.api.typing.SeriesGroupBy.filter(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-filter-dropna-true"></a>`pandas.api.typing.SeriesGroupBy.filter(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-first"></a>

## [`pandas.api.typing.SeriesGroupBy.first`](../../reference/groupby.md#api-typing-seriesgroupby-first)

- [ ] <a id="api-typing-seriesgroupby-first-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.first(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-first-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.first(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-first-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.first(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-first-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.first(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-hist"></a>

## [`pandas.api.typing.SeriesGroupBy.hist`](../../reference/groupby.md#api-typing-seriesgroupby-hist)

- [ ] <a id="api-typing-seriesgroupby-hist-grid-false"></a>`pandas.api.typing.SeriesGroupBy.hist(grid=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-hist-grid-true"></a>`pandas.api.typing.SeriesGroupBy.hist(grid=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-hist-legend-false"></a>`pandas.api.typing.SeriesGroupBy.hist(legend=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-hist-legend-true"></a>`pandas.api.typing.SeriesGroupBy.hist(legend=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-idxmax"></a>

## [`pandas.api.typing.SeriesGroupBy.idxmax`](../../reference/groupby.md#api-typing-seriesgroupby-idxmax)

- [ ] <a id="api-typing-seriesgroupby-idxmax-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.idxmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-idxmax-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.idxmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-idxmin"></a>

## [`pandas.api.typing.SeriesGroupBy.idxmin`](../../reference/groupby.md#api-typing-seriesgroupby-idxmin)

- [ ] <a id="api-typing-seriesgroupby-idxmin-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.idxmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-idxmin-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.idxmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-kurt"></a>

## [`pandas.api.typing.SeriesGroupBy.kurt`](../../reference/groupby.md#api-typing-seriesgroupby-kurt)

- [ ] <a id="api-typing-seriesgroupby-kurt-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.kurt(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-kurt-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.kurt(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-kurt-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.kurt(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-kurt-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.kurt(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-last"></a>

## [`pandas.api.typing.SeriesGroupBy.last`](../../reference/groupby.md#api-typing-seriesgroupby-last)

- [ ] <a id="api-typing-seriesgroupby-last-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.last(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-last-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.last(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-last-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.last(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-last-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.last(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-max"></a>

## [`pandas.api.typing.SeriesGroupBy.max`](../../reference/groupby.md#api-typing-seriesgroupby-max)

- [ ] <a id="api-typing-seriesgroupby-max-engine-cython"></a>`pandas.api.typing.SeriesGroupBy.max(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-seriesgroupby-max-engine-numba"></a>`pandas.api.typing.SeriesGroupBy.max(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-seriesgroupby-max-engine-none"></a>`pandas.api.typing.SeriesGroupBy.max(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-seriesgroupby-max-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.max(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-max-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.max(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-max-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-max-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-mean"></a>

## [`pandas.api.typing.SeriesGroupBy.mean`](../../reference/groupby.md#api-typing-seriesgroupby-mean)

- [ ] <a id="api-typing-seriesgroupby-mean-engine-cython"></a>`pandas.api.typing.SeriesGroupBy.mean(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-seriesgroupby-mean-engine-numba"></a>`pandas.api.typing.SeriesGroupBy.mean(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-seriesgroupby-mean-engine-none"></a>`pandas.api.typing.SeriesGroupBy.mean(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-seriesgroupby-mean-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-mean-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-mean-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-mean-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-median"></a>

## [`pandas.api.typing.SeriesGroupBy.median`](../../reference/groupby.md#api-typing-seriesgroupby-median)

- [ ] <a id="api-typing-seriesgroupby-median-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.median(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-median-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.median(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-median-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-median-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-min"></a>

## [`pandas.api.typing.SeriesGroupBy.min`](../../reference/groupby.md#api-typing-seriesgroupby-min)

- [ ] <a id="api-typing-seriesgroupby-min-engine-cython"></a>`pandas.api.typing.SeriesGroupBy.min(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-seriesgroupby-min-engine-numba"></a>`pandas.api.typing.SeriesGroupBy.min(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-seriesgroupby-min-engine-none"></a>`pandas.api.typing.SeriesGroupBy.min(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-seriesgroupby-min-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.min(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-min-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.min(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-min-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-min-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-ngroup"></a>

## [`pandas.api.typing.SeriesGroupBy.ngroup`](../../reference/groupby.md#api-typing-seriesgroupby-ngroup)

- [ ] <a id="api-typing-seriesgroupby-ngroup-ascending-false"></a>`pandas.api.typing.SeriesGroupBy.ngroup(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-ngroup-ascending-true"></a>`pandas.api.typing.SeriesGroupBy.ngroup(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-nlargest"></a>

## [`pandas.api.typing.SeriesGroupBy.nlargest`](../../reference/groupby.md#api-typing-seriesgroupby-nlargest)

- [ ] <a id="api-typing-seriesgroupby-nlargest-keep-all"></a>`pandas.api.typing.SeriesGroupBy.nlargest(keep='all')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-nlargest-keep-first"></a>`pandas.api.typing.SeriesGroupBy.nlargest(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-nlargest-keep-last"></a>`pandas.api.typing.SeriesGroupBy.nlargest(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual

<a id="section-pandas-api-typing-seriesgroupby-nsmallest"></a>

## [`pandas.api.typing.SeriesGroupBy.nsmallest`](../../reference/groupby.md#api-typing-seriesgroupby-nsmallest)

- [ ] <a id="api-typing-seriesgroupby-nsmallest-keep-all"></a>`pandas.api.typing.SeriesGroupBy.nsmallest(keep='all')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-nsmallest-keep-first"></a>`pandas.api.typing.SeriesGroupBy.nsmallest(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-nsmallest-keep-last"></a>`pandas.api.typing.SeriesGroupBy.nsmallest(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual

<a id="section-pandas-api-typing-seriesgroupby-nth"></a>

## [`pandas.api.typing.SeriesGroupBy.nth`](../../reference/groupby.md#api-typing-seriesgroupby-nth)

- [ ] <a id="api-typing-seriesgroupby-nth-dropna-all"></a>`pandas.api.typing.SeriesGroupBy.nth(dropna='all')` Count missing keys and values separately. Compare surviving groups, labels and denominators. provider annotation
- [ ] <a id="api-typing-seriesgroupby-nth-dropna-any"></a>`pandas.api.typing.SeriesGroupBy.nth(dropna='any')` Count missing keys and values separately. Compare surviving groups, labels and denominators. provider annotation
- [ ] <a id="api-typing-seriesgroupby-nth-dropna-none"></a>`pandas.api.typing.SeriesGroupBy.nth(dropna=None)` Count missing keys and values separately. Compare surviving groups, labels and denominators. provider annotation

<a id="section-pandas-api-typing-seriesgroupby-nunique"></a>

## [`pandas.api.typing.SeriesGroupBy.nunique`](../../reference/groupby.md#api-typing-seriesgroupby-nunique)

- [ ] <a id="api-typing-seriesgroupby-nunique-dropna-false"></a>`pandas.api.typing.SeriesGroupBy.nunique(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-nunique-dropna-true"></a>`pandas.api.typing.SeriesGroupBy.nunique(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-plot"></a>

## [`pandas.api.typing.SeriesGroupBy.plot`](../../reference/groupby.md#api-typing-seriesgroupby-plot)

- [ ] <a id="api-typing-seriesgroupby-plot-legend-false"></a>`pandas.api.typing.SeriesGroupBy.plot(legend=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-seriesgroupby-plot-legend-true"></a>`pandas.api.typing.SeriesGroupBy.plot(legend=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-seriesgroupby-plot-loglog-false"></a>`pandas.api.typing.SeriesGroupBy.plot(loglog=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-seriesgroupby-plot-loglog-true"></a>`pandas.api.typing.SeriesGroupBy.plot(loglog=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-seriesgroupby-plot-logx-false"></a>`pandas.api.typing.SeriesGroupBy.plot(logx=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-seriesgroupby-plot-logx-true"></a>`pandas.api.typing.SeriesGroupBy.plot(logx=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-seriesgroupby-plot-logy-false"></a>`pandas.api.typing.SeriesGroupBy.plot(logy=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-seriesgroupby-plot-logy-true"></a>`pandas.api.typing.SeriesGroupBy.plot(logy=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-seriesgroupby-plot-secondary-y-false"></a>`pandas.api.typing.SeriesGroupBy.plot(secondary_y=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-seriesgroupby-plot-secondary-y-true"></a>`pandas.api.typing.SeriesGroupBy.plot(secondary_y=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-seriesgroupby-plot-table-false"></a>`pandas.api.typing.SeriesGroupBy.plot(table=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-seriesgroupby-plot-table-true"></a>`pandas.api.typing.SeriesGroupBy.plot(table=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-seriesgroupby-plot-use-index-false"></a>`pandas.api.typing.SeriesGroupBy.plot(use_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default
- [ ] <a id="api-typing-seriesgroupby-plot-use-index-true"></a>`pandas.api.typing.SeriesGroupBy.plot(use_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. forwarded default

<a id="section-pandas-api-typing-seriesgroupby-prod"></a>

## [`pandas.api.typing.SeriesGroupBy.prod`](../../reference/groupby.md#api-typing-seriesgroupby-prod)

- [ ] <a id="api-typing-seriesgroupby-prod-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.prod(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-prod-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.prod(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-prod-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.prod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-prod-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.prod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-quantile"></a>

## [`pandas.api.typing.SeriesGroupBy.quantile`](../../reference/groupby.md#api-typing-seriesgroupby-quantile)

- [ ] <a id="api-typing-seriesgroupby-quantile-interpolation-higher"></a>`pandas.api.typing.SeriesGroupBy.quantile(interpolation='higher')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-quantile-interpolation-linear"></a>`pandas.api.typing.SeriesGroupBy.quantile(interpolation='linear')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-quantile-interpolation-lower"></a>`pandas.api.typing.SeriesGroupBy.quantile(interpolation='lower')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-quantile-interpolation-midpoint"></a>`pandas.api.typing.SeriesGroupBy.quantile(interpolation='midpoint')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-quantile-interpolation-nearest"></a>`pandas.api.typing.SeriesGroupBy.quantile(interpolation='nearest')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-quantile-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.quantile(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-quantile-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.quantile(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-rank"></a>

## [`pandas.api.typing.SeriesGroupBy.rank`](../../reference/groupby.md#api-typing-seriesgroupby-rank)

- [ ] <a id="api-typing-seriesgroupby-rank-ascending-false"></a>`pandas.api.typing.SeriesGroupBy.rank(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-rank-ascending-true"></a>`pandas.api.typing.SeriesGroupBy.rank(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-rank-method-average"></a>`pandas.api.typing.SeriesGroupBy.rank(method='average')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-rank-method-dense"></a>`pandas.api.typing.SeriesGroupBy.rank(method='dense')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-rank-method-first"></a>`pandas.api.typing.SeriesGroupBy.rank(method='first')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-rank-method-max"></a>`pandas.api.typing.SeriesGroupBy.rank(method='max')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-rank-method-min"></a>`pandas.api.typing.SeriesGroupBy.rank(method='min')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-rank-na-option-bottom"></a>`pandas.api.typing.SeriesGroupBy.rank(na_option='bottom')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-rank-na-option-keep"></a>`pandas.api.typing.SeriesGroupBy.rank(na_option='keep')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-rank-na-option-top"></a>`pandas.api.typing.SeriesGroupBy.rank(na_option='top')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-rank-pct-false"></a>`pandas.api.typing.SeriesGroupBy.rank(pct=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-rank-pct-true"></a>`pandas.api.typing.SeriesGroupBy.rank(pct=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-resample"></a>

## [`pandas.api.typing.SeriesGroupBy.resample`](../../reference/groupby.md#api-typing-seriesgroupby-resample)

- [ ] <a id="api-typing-seriesgroupby-resample-closed-left"></a>`pandas.api.typing.SeriesGroupBy.resample(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-resample-closed-right"></a>`pandas.api.typing.SeriesGroupBy.resample(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-resample-closed-none"></a>`pandas.api.typing.SeriesGroupBy.resample(closed=None)` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-seriesgroupby-resample-convention-e"></a>`pandas.api.typing.SeriesGroupBy.resample(convention='e')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-resample-convention-end"></a>`pandas.api.typing.SeriesGroupBy.resample(convention='end')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-resample-convention-s"></a>`pandas.api.typing.SeriesGroupBy.resample(convention='s')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-resample-convention-start"></a>`pandas.api.typing.SeriesGroupBy.resample(convention='start')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-resample-convention-none"></a>`pandas.api.typing.SeriesGroupBy.resample(convention=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-seriesgroupby-resample-group-keys-false"></a>`pandas.api.typing.SeriesGroupBy.resample(group_keys=False)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-resample-group-keys-true"></a>`pandas.api.typing.SeriesGroupBy.resample(group_keys=True)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-resample-include-groups-false"></a>`pandas.api.typing.SeriesGroupBy.resample(include_groups=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-resample-include-groups-true"></a>`pandas.api.typing.SeriesGroupBy.resample(include_groups=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-resample-label-left"></a>`pandas.api.typing.SeriesGroupBy.resample(label='left')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-resample-label-right"></a>`pandas.api.typing.SeriesGroupBy.resample(label='right')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-seriesgroupby-resample-label-none"></a>`pandas.api.typing.SeriesGroupBy.resample(label=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-api-typing-seriesgroupby-rolling"></a>

## [`pandas.api.typing.SeriesGroupBy.rolling`](../../reference/groupby.md#api-typing-seriesgroupby-rolling)

- [ ] <a id="api-typing-seriesgroupby-rolling-center-false"></a>`pandas.api.typing.SeriesGroupBy.rolling(center=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-rolling-center-true"></a>`pandas.api.typing.SeriesGroupBy.rolling(center=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-rolling-closed-both"></a>`pandas.api.typing.SeriesGroupBy.rolling(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-seriesgroupby-rolling-closed-left"></a>`pandas.api.typing.SeriesGroupBy.rolling(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-seriesgroupby-rolling-closed-neither"></a>`pandas.api.typing.SeriesGroupBy.rolling(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-seriesgroupby-rolling-closed-right"></a>`pandas.api.typing.SeriesGroupBy.rolling(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-seriesgroupby-rolling-closed-none"></a>`pandas.api.typing.SeriesGroupBy.rolling(closed=None)` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-typing-seriesgroupby-rolling-method-single"></a>`pandas.api.typing.SeriesGroupBy.rolling(method='single')` Enumerate each window from its bounds. Check closure, centering, step, minimum observations and irregular timestamps. docstring, manual
- [ ] <a id="api-typing-seriesgroupby-rolling-method-table"></a>`pandas.api.typing.SeriesGroupBy.rolling(method='table')` Enumerate each window from its bounds. Check closure, centering, step, minimum observations and irregular timestamps. docstring, manual

<a id="section-pandas-api-typing-seriesgroupby-sample"></a>

## [`pandas.api.typing.SeriesGroupBy.sample`](../../reference/groupby.md#api-typing-seriesgroupby-sample)

- [ ] <a id="api-typing-seriesgroupby-sample-replace-false"></a>`pandas.api.typing.SeriesGroupBy.sample(replace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-sample-replace-true"></a>`pandas.api.typing.SeriesGroupBy.sample(replace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-sem"></a>

## [`pandas.api.typing.SeriesGroupBy.sem`](../../reference/groupby.md#api-typing-seriesgroupby-sem)

- [ ] <a id="api-typing-seriesgroupby-sem-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.sem(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-sem-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.sem(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-sem-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.sem(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-sem-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.sem(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-skew"></a>

## [`pandas.api.typing.SeriesGroupBy.skew`](../../reference/groupby.md#api-typing-seriesgroupby-skew)

- [ ] <a id="api-typing-seriesgroupby-skew-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.skew(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-skew-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.skew(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-skew-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.skew(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-skew-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.skew(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-std"></a>

## [`pandas.api.typing.SeriesGroupBy.std`](../../reference/groupby.md#api-typing-seriesgroupby-std)

- [ ] <a id="api-typing-seriesgroupby-std-engine-cython"></a>`pandas.api.typing.SeriesGroupBy.std(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-seriesgroupby-std-engine-numba"></a>`pandas.api.typing.SeriesGroupBy.std(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-seriesgroupby-std-engine-none"></a>`pandas.api.typing.SeriesGroupBy.std(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-seriesgroupby-std-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-std-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-std-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-std-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-sum"></a>

## [`pandas.api.typing.SeriesGroupBy.sum`](../../reference/groupby.md#api-typing-seriesgroupby-sum)

- [ ] <a id="api-typing-seriesgroupby-sum-engine-cython"></a>`pandas.api.typing.SeriesGroupBy.sum(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-seriesgroupby-sum-engine-numba"></a>`pandas.api.typing.SeriesGroupBy.sum(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-seriesgroupby-sum-engine-none"></a>`pandas.api.typing.SeriesGroupBy.sum(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-seriesgroupby-sum-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-sum-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-sum-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.sum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-sum-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.sum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-transform"></a>

## [`pandas.api.typing.SeriesGroupBy.transform`](../../reference/groupby.md#api-typing-seriesgroupby-transform)

- [ ] <a id="api-typing-seriesgroupby-transform-engine-cython"></a>`pandas.api.typing.SeriesGroupBy.transform(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list
- [ ] <a id="api-typing-seriesgroupby-transform-engine-numba"></a>`pandas.api.typing.SeriesGroupBy.transform(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list

<a id="section-pandas-api-typing-seriesgroupby-value-counts"></a>

## [`pandas.api.typing.SeriesGroupBy.value_counts`](../../reference/groupby.md#api-typing-seriesgroupby-value-counts)

- [ ] <a id="api-typing-seriesgroupby-value-counts-ascending-false"></a>`pandas.api.typing.SeriesGroupBy.value_counts(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-value-counts-ascending-true"></a>`pandas.api.typing.SeriesGroupBy.value_counts(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-value-counts-dropna-false"></a>`pandas.api.typing.SeriesGroupBy.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-value-counts-dropna-true"></a>`pandas.api.typing.SeriesGroupBy.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-value-counts-normalize-false"></a>`pandas.api.typing.SeriesGroupBy.value_counts(normalize=False)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-value-counts-normalize-true"></a>`pandas.api.typing.SeriesGroupBy.value_counts(normalize=True)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-value-counts-sort-false"></a>`pandas.api.typing.SeriesGroupBy.value_counts(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-value-counts-sort-true"></a>`pandas.api.typing.SeriesGroupBy.value_counts(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-api-typing-seriesgroupby-var"></a>

## [`pandas.api.typing.SeriesGroupBy.var`](../../reference/groupby.md#api-typing-seriesgroupby-var)

- [ ] <a id="api-typing-seriesgroupby-var-engine-cython"></a>`pandas.api.typing.SeriesGroupBy.var(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-seriesgroupby-var-engine-numba"></a>`pandas.api.typing.SeriesGroupBy.var(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-seriesgroupby-var-engine-none"></a>`pandas.api.typing.SeriesGroupBy.var(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-seriesgroupby-var-numeric-only-false"></a>`pandas.api.typing.SeriesGroupBy.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-var-numeric-only-true"></a>`pandas.api.typing.SeriesGroupBy.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-var-skipna-false"></a>`pandas.api.typing.SeriesGroupBy.var(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-seriesgroupby-var-skipna-true"></a>`pandas.api.typing.SeriesGroupBy.var(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
