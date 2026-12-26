# Parameter choices for Other members in groupby

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-first"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.first`](../../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-first)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-first-numeric-only-false"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.first(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-first-numeric-only-true"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.first(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-first-skipna-false"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.first(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-first-skipna-true"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.first(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-interpolate"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate`](../../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-interpolate)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-axis-columns"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-axis-index"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-axis-rows"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-axis-0"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-axis-1"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-axis-none"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-limit-area-inside"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-limit-area-outside"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-limit-direction-backward"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(limit_direction='backward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-limit-direction-both"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(limit_direction='both')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-limit-direction-forward"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(limit_direction='forward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-akima"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='akima')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-barycentric"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='barycentric')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-cubic"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='cubic')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-cubicspline"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='cubicspline')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-from-derivatives"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='from_derivatives')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-index"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='index')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-krogh"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='krogh')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-linear"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='linear')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-nearest"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='nearest')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-pchip"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='pchip')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-piecewise-polynomial"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='piecewise_polynomial')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-polynomial"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='polynomial')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-quadratic"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='quadratic')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-slinear"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='slinear')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-spline"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='spline')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-time"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='time')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-values"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='values')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-datetimeindexresamplergroupby-interpolate-method-zero"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.interpolate(method='zero')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-last"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.last`](../../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-last)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-last-numeric-only-false"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.last(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-last-numeric-only-true"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.last(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-last-skipna-false"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.last(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-last-skipna-true"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.last(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-max"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.max`](../../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-max)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-max-numeric-only-false"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.max(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-max-numeric-only-true"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.max(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-mean"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.mean`](../../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-mean)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-mean-numeric-only-false"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-mean-numeric-only-true"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-median"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.median`](../../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-median)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-median-numeric-only-false"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.median(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-median-numeric-only-true"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.median(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-min"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.min`](../../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-min)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-min-numeric-only-false"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.min(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-min-numeric-only-true"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.min(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-prod"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.prod`](../../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-prod)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-prod-numeric-only-false"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.prod(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-prod-numeric-only-true"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.prod(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-sem"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.sem`](../../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-sem)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-sem-numeric-only-false"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.sem(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-sem-numeric-only-true"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.sem(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-std"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.std`](../../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-std)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-std-numeric-only-false"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-std-numeric-only-true"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-sum"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.sum`](../../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-sum)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-sum-numeric-only-false"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-sum-numeric-only-true"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-var"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.var`](../../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-var)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-var-numeric-only-false"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-datetimeindexresamplergroupby-var-numeric-only-true"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-apply"></a>

## [`pandas.api.typing.ExpandingGroupBy.apply`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-apply)

- [ ] <a id="api-typing-expandinggroupby-apply-engine-cython"></a>`pandas.api.typing.ExpandingGroupBy.apply(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-apply-engine-numba"></a>`pandas.api.typing.ExpandingGroupBy.apply(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-apply-engine-none"></a>`pandas.api.typing.ExpandingGroupBy.apply(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-apply-raw-false"></a>`pandas.api.typing.ExpandingGroupBy.apply(raw=False)` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-apply-raw-true"></a>`pandas.api.typing.ExpandingGroupBy.apply(raw=True)` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-corr"></a>

## [`pandas.api.typing.ExpandingGroupBy.corr`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-corr)

- [ ] <a id="api-typing-expandinggroupby-corr-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.corr(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-corr-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.corr(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-corr-pairwise-false"></a>`pandas.api.typing.ExpandingGroupBy.corr(pairwise=False)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-expandinggroupby-corr-pairwise-none"></a>`pandas.api.typing.ExpandingGroupBy.corr(pairwise=None)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-expandinggroupby-corr-pairwise-true"></a>`pandas.api.typing.ExpandingGroupBy.corr(pairwise=True)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation

<a id="section-pandas-api-typing-expandinggroupby-count"></a>

## [`pandas.api.typing.ExpandingGroupBy.count`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-count)

- [ ] <a id="api-typing-expandinggroupby-count-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.count(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-count-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.count(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-cov"></a>

## [`pandas.api.typing.ExpandingGroupBy.cov`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-cov)

- [ ] <a id="api-typing-expandinggroupby-cov-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.cov(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-cov-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.cov(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-cov-pairwise-false"></a>`pandas.api.typing.ExpandingGroupBy.cov(pairwise=False)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-expandinggroupby-cov-pairwise-none"></a>`pandas.api.typing.ExpandingGroupBy.cov(pairwise=None)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-expandinggroupby-cov-pairwise-true"></a>`pandas.api.typing.ExpandingGroupBy.cov(pairwise=True)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation

<a id="section-pandas-api-typing-expandinggroupby-first"></a>

## [`pandas.api.typing.ExpandingGroupBy.first`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-first)

- [ ] <a id="api-typing-expandinggroupby-first-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.first(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-first-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.first(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-kurt"></a>

## [`pandas.api.typing.ExpandingGroupBy.kurt`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-kurt)

- [ ] <a id="api-typing-expandinggroupby-kurt-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.kurt(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-kurt-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.kurt(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-last"></a>

## [`pandas.api.typing.ExpandingGroupBy.last`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-last)

- [ ] <a id="api-typing-expandinggroupby-last-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.last(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-last-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.last(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-max"></a>

## [`pandas.api.typing.ExpandingGroupBy.max`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-max)

- [ ] <a id="api-typing-expandinggroupby-max-engine-cython"></a>`pandas.api.typing.ExpandingGroupBy.max(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-max-engine-numba"></a>`pandas.api.typing.ExpandingGroupBy.max(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-max-engine-none"></a>`pandas.api.typing.ExpandingGroupBy.max(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-max-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.max(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-max-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.max(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-mean"></a>

## [`pandas.api.typing.ExpandingGroupBy.mean`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-mean)

- [ ] <a id="api-typing-expandinggroupby-mean-engine-cython"></a>`pandas.api.typing.ExpandingGroupBy.mean(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-mean-engine-numba"></a>`pandas.api.typing.ExpandingGroupBy.mean(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-mean-engine-none"></a>`pandas.api.typing.ExpandingGroupBy.mean(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-mean-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-mean-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-median"></a>

## [`pandas.api.typing.ExpandingGroupBy.median`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-median)

- [ ] <a id="api-typing-expandinggroupby-median-engine-cython"></a>`pandas.api.typing.ExpandingGroupBy.median(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-median-engine-numba"></a>`pandas.api.typing.ExpandingGroupBy.median(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-median-engine-none"></a>`pandas.api.typing.ExpandingGroupBy.median(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-median-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.median(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-median-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.median(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-min"></a>

## [`pandas.api.typing.ExpandingGroupBy.min`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-min)

- [ ] <a id="api-typing-expandinggroupby-min-engine-cython"></a>`pandas.api.typing.ExpandingGroupBy.min(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-min-engine-numba"></a>`pandas.api.typing.ExpandingGroupBy.min(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-min-engine-none"></a>`pandas.api.typing.ExpandingGroupBy.min(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-min-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.min(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-min-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.min(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-nunique"></a>

## [`pandas.api.typing.ExpandingGroupBy.nunique`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-nunique)

- [ ] <a id="api-typing-expandinggroupby-nunique-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.nunique(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-nunique-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.nunique(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-quantile"></a>

## [`pandas.api.typing.ExpandingGroupBy.quantile`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-quantile)

- [ ] <a id="api-typing-expandinggroupby-quantile-interpolation-higher"></a>`pandas.api.typing.ExpandingGroupBy.quantile(interpolation='higher')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation
- [ ] <a id="api-typing-expandinggroupby-quantile-interpolation-linear"></a>`pandas.api.typing.ExpandingGroupBy.quantile(interpolation='linear')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation
- [ ] <a id="api-typing-expandinggroupby-quantile-interpolation-lower"></a>`pandas.api.typing.ExpandingGroupBy.quantile(interpolation='lower')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation
- [ ] <a id="api-typing-expandinggroupby-quantile-interpolation-midpoint"></a>`pandas.api.typing.ExpandingGroupBy.quantile(interpolation='midpoint')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation
- [ ] <a id="api-typing-expandinggroupby-quantile-interpolation-nearest"></a>`pandas.api.typing.ExpandingGroupBy.quantile(interpolation='nearest')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation
- [ ] <a id="api-typing-expandinggroupby-quantile-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.quantile(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-quantile-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.quantile(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-rank"></a>

## [`pandas.api.typing.ExpandingGroupBy.rank`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-rank)

- [ ] <a id="api-typing-expandinggroupby-rank-ascending-false"></a>`pandas.api.typing.ExpandingGroupBy.rank(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-rank-ascending-true"></a>`pandas.api.typing.ExpandingGroupBy.rank(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-rank-method-average"></a>`pandas.api.typing.ExpandingGroupBy.rank(method='average')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation
- [ ] <a id="api-typing-expandinggroupby-rank-method-max"></a>`pandas.api.typing.ExpandingGroupBy.rank(method='max')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation
- [ ] <a id="api-typing-expandinggroupby-rank-method-min"></a>`pandas.api.typing.ExpandingGroupBy.rank(method='min')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation
- [ ] <a id="api-typing-expandinggroupby-rank-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.rank(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-rank-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.rank(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-rank-pct-false"></a>`pandas.api.typing.ExpandingGroupBy.rank(pct=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-rank-pct-true"></a>`pandas.api.typing.ExpandingGroupBy.rank(pct=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-sem"></a>

## [`pandas.api.typing.ExpandingGroupBy.sem`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-sem)

- [ ] <a id="api-typing-expandinggroupby-sem-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.sem(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-sem-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.sem(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-skew"></a>

## [`pandas.api.typing.ExpandingGroupBy.skew`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-skew)

- [ ] <a id="api-typing-expandinggroupby-skew-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.skew(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-skew-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.skew(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-std"></a>

## [`pandas.api.typing.ExpandingGroupBy.std`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-std)

- [ ] <a id="api-typing-expandinggroupby-std-engine-cython"></a>`pandas.api.typing.ExpandingGroupBy.std(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-std-engine-numba"></a>`pandas.api.typing.ExpandingGroupBy.std(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-std-engine-none"></a>`pandas.api.typing.ExpandingGroupBy.std(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-std-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-std-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-sum"></a>

## [`pandas.api.typing.ExpandingGroupBy.sum`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-sum)

- [ ] <a id="api-typing-expandinggroupby-sum-engine-cython"></a>`pandas.api.typing.ExpandingGroupBy.sum(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-sum-engine-numba"></a>`pandas.api.typing.ExpandingGroupBy.sum(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-sum-engine-none"></a>`pandas.api.typing.ExpandingGroupBy.sum(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-sum-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-sum-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-expandinggroupby-var"></a>

## [`pandas.api.typing.ExpandingGroupBy.var`](../../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-var)

- [ ] <a id="api-typing-expandinggroupby-var-engine-cython"></a>`pandas.api.typing.ExpandingGroupBy.var(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-var-engine-numba"></a>`pandas.api.typing.ExpandingGroupBy.var(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-var-engine-none"></a>`pandas.api.typing.ExpandingGroupBy.var(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expandinggroupby-var-numeric-only-false"></a>`pandas.api.typing.ExpandingGroupBy.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-expandinggroupby-var-numeric-only-true"></a>`pandas.api.typing.ExpandingGroupBy.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-exponentialmovingwindowgroupby-corr"></a>

## [`pandas.api.typing.ExponentialMovingWindowGroupBy.corr`](../../objects/api.typing/ExponentialMovingWindowGroupBy.md#api-typing-exponentialmovingwindowgroupby-corr)

- [ ] <a id="api-typing-exponentialmovingwindowgroupby-corr-numeric-only-false"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.corr(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-corr-numeric-only-true"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.corr(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-corr-pairwise-false"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.corr(pairwise=False)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-corr-pairwise-none"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.corr(pairwise=None)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-corr-pairwise-true"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.corr(pairwise=True)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation

<a id="section-pandas-api-typing-exponentialmovingwindowgroupby-cov"></a>

## [`pandas.api.typing.ExponentialMovingWindowGroupBy.cov`](../../objects/api.typing/ExponentialMovingWindowGroupBy.md#api-typing-exponentialmovingwindowgroupby-cov)

- [ ] <a id="api-typing-exponentialmovingwindowgroupby-cov-bias-false"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.cov(bias=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-cov-bias-true"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.cov(bias=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-cov-numeric-only-false"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.cov(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-cov-numeric-only-true"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.cov(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-cov-pairwise-false"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.cov(pairwise=False)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-cov-pairwise-none"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.cov(pairwise=None)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-cov-pairwise-true"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.cov(pairwise=True)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation

<a id="section-pandas-api-typing-exponentialmovingwindowgroupby-mean"></a>

## [`pandas.api.typing.ExponentialMovingWindowGroupBy.mean`](../../objects/api.typing/ExponentialMovingWindowGroupBy.md#api-typing-exponentialmovingwindowgroupby-mean)

- [ ] <a id="api-typing-exponentialmovingwindowgroupby-mean-numeric-only-false"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-mean-numeric-only-true"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-exponentialmovingwindowgroupby-std"></a>

## [`pandas.api.typing.ExponentialMovingWindowGroupBy.std`](../../objects/api.typing/ExponentialMovingWindowGroupBy.md#api-typing-exponentialmovingwindowgroupby-std)

- [ ] <a id="api-typing-exponentialmovingwindowgroupby-std-bias-false"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.std(bias=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-std-bias-true"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.std(bias=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-std-numeric-only-false"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-std-numeric-only-true"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-exponentialmovingwindowgroupby-sum"></a>

## [`pandas.api.typing.ExponentialMovingWindowGroupBy.sum`](../../objects/api.typing/ExponentialMovingWindowGroupBy.md#api-typing-exponentialmovingwindowgroupby-sum)

- [ ] <a id="api-typing-exponentialmovingwindowgroupby-sum-numeric-only-false"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-sum-numeric-only-true"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-exponentialmovingwindowgroupby-var"></a>

## [`pandas.api.typing.ExponentialMovingWindowGroupBy.var`](../../objects/api.typing/ExponentialMovingWindowGroupBy.md#api-typing-exponentialmovingwindowgroupby-var)

- [ ] <a id="api-typing-exponentialmovingwindowgroupby-var-bias-false"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.var(bias=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-var-bias-true"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.var(bias=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-var-numeric-only-false"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-exponentialmovingwindowgroupby-var-numeric-only-true"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-periodindexresamplergroupby-first"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.first`](../../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-first)

- [ ] <a id="api-typing-periodindexresamplergroupby-first-numeric-only-false"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.first(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-first-numeric-only-true"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.first(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-first-skipna-false"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.first(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-first-skipna-true"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.first(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-api-typing-periodindexresamplergroupby-interpolate"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate`](../../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-interpolate)

- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-axis-columns"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-axis-index"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-axis-rows"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-axis-0"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-axis-1"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-axis-none"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-limit-area-inside"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-limit-area-outside"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-limit-direction-backward"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(limit_direction='backward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-limit-direction-both"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(limit_direction='both')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-limit-direction-forward"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(limit_direction='forward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-akima"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='akima')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-barycentric"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='barycentric')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-cubic"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='cubic')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-cubicspline"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='cubicspline')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-from-derivatives"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='from_derivatives')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-index"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='index')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-krogh"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='krogh')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-linear"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='linear')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-nearest"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='nearest')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-pchip"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='pchip')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-piecewise-polynomial"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='piecewise_polynomial')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-polynomial"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='polynomial')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-quadratic"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='quadratic')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-slinear"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='slinear')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-spline"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='spline')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-time"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='time')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-values"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='values')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-periodindexresamplergroupby-interpolate-method-zero"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.interpolate(method='zero')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-api-typing-periodindexresamplergroupby-last"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.last`](../../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-last)

- [ ] <a id="api-typing-periodindexresamplergroupby-last-numeric-only-false"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.last(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-last-numeric-only-true"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.last(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-last-skipna-false"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.last(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-last-skipna-true"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.last(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-api-typing-periodindexresamplergroupby-max"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.max`](../../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-max)

- [ ] <a id="api-typing-periodindexresamplergroupby-max-numeric-only-false"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.max(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-max-numeric-only-true"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.max(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-periodindexresamplergroupby-mean"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.mean`](../../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-mean)

- [ ] <a id="api-typing-periodindexresamplergroupby-mean-numeric-only-false"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-mean-numeric-only-true"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-periodindexresamplergroupby-median"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.median`](../../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-median)

- [ ] <a id="api-typing-periodindexresamplergroupby-median-numeric-only-false"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.median(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-median-numeric-only-true"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.median(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-periodindexresamplergroupby-min"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.min`](../../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-min)

- [ ] <a id="api-typing-periodindexresamplergroupby-min-numeric-only-false"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.min(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-min-numeric-only-true"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.min(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-periodindexresamplergroupby-prod"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.prod`](../../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-prod)

- [ ] <a id="api-typing-periodindexresamplergroupby-prod-numeric-only-false"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.prod(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-prod-numeric-only-true"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.prod(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-periodindexresamplergroupby-sem"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.sem`](../../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-sem)

- [ ] <a id="api-typing-periodindexresamplergroupby-sem-numeric-only-false"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.sem(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-sem-numeric-only-true"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.sem(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-periodindexresamplergroupby-std"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.std`](../../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-std)

- [ ] <a id="api-typing-periodindexresamplergroupby-std-numeric-only-false"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-std-numeric-only-true"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-periodindexresamplergroupby-sum"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.sum`](../../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-sum)

- [ ] <a id="api-typing-periodindexresamplergroupby-sum-numeric-only-false"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-sum-numeric-only-true"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-periodindexresamplergroupby-var"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.var`](../../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-var)

- [ ] <a id="api-typing-periodindexresamplergroupby-var-numeric-only-false"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-periodindexresamplergroupby-var-numeric-only-true"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-apply"></a>

## [`pandas.api.typing.RollingGroupBy.apply`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-apply)

- [ ] <a id="api-typing-rollinggroupby-apply-engine-cython"></a>`pandas.api.typing.RollingGroupBy.apply(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-apply-engine-numba"></a>`pandas.api.typing.RollingGroupBy.apply(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-apply-engine-none"></a>`pandas.api.typing.RollingGroupBy.apply(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-apply-raw-false"></a>`pandas.api.typing.RollingGroupBy.apply(raw=False)` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-apply-raw-true"></a>`pandas.api.typing.RollingGroupBy.apply(raw=True)` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-corr"></a>

## [`pandas.api.typing.RollingGroupBy.corr`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-corr)

- [ ] <a id="api-typing-rollinggroupby-corr-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.corr(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-corr-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.corr(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-corr-pairwise-false"></a>`pandas.api.typing.RollingGroupBy.corr(pairwise=False)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-rollinggroupby-corr-pairwise-none"></a>`pandas.api.typing.RollingGroupBy.corr(pairwise=None)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-rollinggroupby-corr-pairwise-true"></a>`pandas.api.typing.RollingGroupBy.corr(pairwise=True)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation

<a id="section-pandas-api-typing-rollinggroupby-count"></a>

## [`pandas.api.typing.RollingGroupBy.count`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-count)

- [ ] <a id="api-typing-rollinggroupby-count-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.count(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-count-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.count(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-cov"></a>

## [`pandas.api.typing.RollingGroupBy.cov`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-cov)

- [ ] <a id="api-typing-rollinggroupby-cov-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.cov(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-cov-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.cov(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-cov-pairwise-false"></a>`pandas.api.typing.RollingGroupBy.cov(pairwise=False)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-rollinggroupby-cov-pairwise-none"></a>`pandas.api.typing.RollingGroupBy.cov(pairwise=None)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-rollinggroupby-cov-pairwise-true"></a>`pandas.api.typing.RollingGroupBy.cov(pairwise=True)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation

<a id="section-pandas-api-typing-rollinggroupby-first"></a>

## [`pandas.api.typing.RollingGroupBy.first`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-first)

- [ ] <a id="api-typing-rollinggroupby-first-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.first(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-first-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.first(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-kurt"></a>

## [`pandas.api.typing.RollingGroupBy.kurt`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-kurt)

- [ ] <a id="api-typing-rollinggroupby-kurt-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.kurt(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-kurt-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.kurt(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-last"></a>

## [`pandas.api.typing.RollingGroupBy.last`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-last)

- [ ] <a id="api-typing-rollinggroupby-last-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.last(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-last-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.last(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-max"></a>

## [`pandas.api.typing.RollingGroupBy.max`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-max)

- [ ] <a id="api-typing-rollinggroupby-max-engine-cython"></a>`pandas.api.typing.RollingGroupBy.max(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-max-engine-numba"></a>`pandas.api.typing.RollingGroupBy.max(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-max-engine-none"></a>`pandas.api.typing.RollingGroupBy.max(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-max-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.max(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-max-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.max(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-mean"></a>

## [`pandas.api.typing.RollingGroupBy.mean`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-mean)

- [ ] <a id="api-typing-rollinggroupby-mean-engine-cython"></a>`pandas.api.typing.RollingGroupBy.mean(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-mean-engine-numba"></a>`pandas.api.typing.RollingGroupBy.mean(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-mean-engine-none"></a>`pandas.api.typing.RollingGroupBy.mean(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-mean-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-mean-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-median"></a>

## [`pandas.api.typing.RollingGroupBy.median`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-median)

- [ ] <a id="api-typing-rollinggroupby-median-engine-cython"></a>`pandas.api.typing.RollingGroupBy.median(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-median-engine-numba"></a>`pandas.api.typing.RollingGroupBy.median(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-median-engine-none"></a>`pandas.api.typing.RollingGroupBy.median(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-median-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.median(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-median-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.median(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-min"></a>

## [`pandas.api.typing.RollingGroupBy.min`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-min)

- [ ] <a id="api-typing-rollinggroupby-min-engine-cython"></a>`pandas.api.typing.RollingGroupBy.min(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-min-engine-numba"></a>`pandas.api.typing.RollingGroupBy.min(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-min-engine-none"></a>`pandas.api.typing.RollingGroupBy.min(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-min-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.min(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-min-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.min(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-nunique"></a>

## [`pandas.api.typing.RollingGroupBy.nunique`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-nunique)

- [ ] <a id="api-typing-rollinggroupby-nunique-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.nunique(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-nunique-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.nunique(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-quantile"></a>

## [`pandas.api.typing.RollingGroupBy.quantile`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-quantile)

- [ ] <a id="api-typing-rollinggroupby-quantile-interpolation-higher"></a>`pandas.api.typing.RollingGroupBy.quantile(interpolation='higher')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation
- [ ] <a id="api-typing-rollinggroupby-quantile-interpolation-linear"></a>`pandas.api.typing.RollingGroupBy.quantile(interpolation='linear')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation
- [ ] <a id="api-typing-rollinggroupby-quantile-interpolation-lower"></a>`pandas.api.typing.RollingGroupBy.quantile(interpolation='lower')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation
- [ ] <a id="api-typing-rollinggroupby-quantile-interpolation-midpoint"></a>`pandas.api.typing.RollingGroupBy.quantile(interpolation='midpoint')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation
- [ ] <a id="api-typing-rollinggroupby-quantile-interpolation-nearest"></a>`pandas.api.typing.RollingGroupBy.quantile(interpolation='nearest')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation
- [ ] <a id="api-typing-rollinggroupby-quantile-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.quantile(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-quantile-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.quantile(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-rank"></a>

## [`pandas.api.typing.RollingGroupBy.rank`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-rank)

- [ ] <a id="api-typing-rollinggroupby-rank-ascending-false"></a>`pandas.api.typing.RollingGroupBy.rank(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-rank-ascending-true"></a>`pandas.api.typing.RollingGroupBy.rank(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-rank-method-average"></a>`pandas.api.typing.RollingGroupBy.rank(method='average')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation
- [ ] <a id="api-typing-rollinggroupby-rank-method-max"></a>`pandas.api.typing.RollingGroupBy.rank(method='max')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation
- [ ] <a id="api-typing-rollinggroupby-rank-method-min"></a>`pandas.api.typing.RollingGroupBy.rank(method='min')` Compute each group separately, including an empty category. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation
- [ ] <a id="api-typing-rollinggroupby-rank-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.rank(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-rank-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.rank(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-rank-pct-false"></a>`pandas.api.typing.RollingGroupBy.rank(pct=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-rank-pct-true"></a>`pandas.api.typing.RollingGroupBy.rank(pct=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-sem"></a>

## [`pandas.api.typing.RollingGroupBy.sem`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-sem)

- [ ] <a id="api-typing-rollinggroupby-sem-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.sem(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-sem-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.sem(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-skew"></a>

## [`pandas.api.typing.RollingGroupBy.skew`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-skew)

- [ ] <a id="api-typing-rollinggroupby-skew-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.skew(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-skew-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.skew(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-std"></a>

## [`pandas.api.typing.RollingGroupBy.std`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-std)

- [ ] <a id="api-typing-rollinggroupby-std-engine-cython"></a>`pandas.api.typing.RollingGroupBy.std(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-std-engine-numba"></a>`pandas.api.typing.RollingGroupBy.std(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-std-engine-none"></a>`pandas.api.typing.RollingGroupBy.std(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-std-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-std-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-sum"></a>

## [`pandas.api.typing.RollingGroupBy.sum`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-sum)

- [ ] <a id="api-typing-rollinggroupby-sum-engine-cython"></a>`pandas.api.typing.RollingGroupBy.sum(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-sum-engine-numba"></a>`pandas.api.typing.RollingGroupBy.sum(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-sum-engine-none"></a>`pandas.api.typing.RollingGroupBy.sum(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-sum-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-sum-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-rollinggroupby-var"></a>

## [`pandas.api.typing.RollingGroupBy.var`](../../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-var)

- [ ] <a id="api-typing-rollinggroupby-var-engine-cython"></a>`pandas.api.typing.RollingGroupBy.var(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-var-engine-numba"></a>`pandas.api.typing.RollingGroupBy.var(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-var-engine-none"></a>`pandas.api.typing.RollingGroupBy.var(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rollinggroupby-var-numeric-only-false"></a>`pandas.api.typing.RollingGroupBy.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-rollinggroupby-var-numeric-only-true"></a>`pandas.api.typing.RollingGroupBy.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-first"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.first`](../../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-first)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-first-numeric-only-false"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.first(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-first-numeric-only-true"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.first(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-first-skipna-false"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.first(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-first-skipna-true"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.first(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-interpolate"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate`](../../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-interpolate)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-axis-columns"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-axis-index"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-axis-rows"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-axis-0"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-axis-1"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-axis-none"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-limit-area-inside"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-limit-area-outside"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-limit-direction-backward"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(limit_direction='backward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-limit-direction-both"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(limit_direction='both')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-limit-direction-forward"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(limit_direction='forward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-akima"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='akima')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-barycentric"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='barycentric')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-cubic"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='cubic')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-cubicspline"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='cubicspline')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-from-derivatives"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='from_derivatives')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-index"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='index')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-krogh"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='krogh')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-linear"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='linear')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-nearest"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='nearest')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-pchip"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='pchip')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-piecewise-polynomial"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='piecewise_polynomial')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-polynomial"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='polynomial')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-quadratic"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='quadratic')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-slinear"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='slinear')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-spline"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='spline')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-time"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='time')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-values"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='values')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-interpolate-method-zero"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.interpolate(method='zero')` Compute each group separately, including an empty category. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-last"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.last`](../../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-last)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-last-numeric-only-false"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.last(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-last-numeric-only-true"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.last(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-last-skipna-false"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.last(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-last-skipna-true"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.last(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-max"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.max`](../../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-max)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-max-numeric-only-false"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.max(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-max-numeric-only-true"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.max(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-mean"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.mean`](../../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-mean)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-mean-numeric-only-false"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-mean-numeric-only-true"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-median"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.median`](../../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-median)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-median-numeric-only-false"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.median(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-median-numeric-only-true"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.median(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-min"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.min`](../../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-min)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-min-numeric-only-false"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.min(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-min-numeric-only-true"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.min(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-prod"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.prod`](../../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-prod)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-prod-numeric-only-false"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.prod(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-prod-numeric-only-true"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.prod(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-sem"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.sem`](../../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-sem)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-sem-numeric-only-false"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.sem(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-sem-numeric-only-true"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.sem(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-std"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.std`](../../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-std)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-std-numeric-only-false"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-std-numeric-only-true"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-sum"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.sum`](../../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-sum)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-sum-numeric-only-false"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-sum-numeric-only-true"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-var"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.var`](../../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-var)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-var-numeric-only-false"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="api-typing-timedeltaindexresamplergroupby-var-numeric-only-true"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
