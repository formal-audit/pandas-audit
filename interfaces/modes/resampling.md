# Parameter choices for Resampling

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[api.typing.Resampler.first](#section-pandas-api-typing-resampler-first) · [api.typing.Resampler.interpolate](#section-pandas-api-typing-resampler-interpolate) · [api.typing.Resampler.last](#section-pandas-api-typing-resampler-last) · [api.typing.Resampler.max](#section-pandas-api-typing-resampler-max) · [api.typing.Resampler.mean](#section-pandas-api-typing-resampler-mean) · [api.typing.Resampler.median](#section-pandas-api-typing-resampler-median) · [api.typing.Resampler.min](#section-pandas-api-typing-resampler-min) · [api.typing.Resampler.prod](#section-pandas-api-typing-resampler-prod) · [api.typing.Resampler.sem](#section-pandas-api-typing-resampler-sem) · [api.typing.Resampler.std](#section-pandas-api-typing-resampler-std) · [api.typing.Resampler.sum](#section-pandas-api-typing-resampler-sum) · [api.typing.Resampler.var](#section-pandas-api-typing-resampler-var)

<a id="section-pandas-api-typing-resampler-first"></a>

## [`pandas.api.typing.Resampler.first`](../../reference/resampling.md#api-typing-resampler-first)

- [ ] <a id="api-typing-resampler-first-numeric-only-false"></a>`pandas.api.typing.Resampler.first(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-first-numeric-only-true"></a>`pandas.api.typing.Resampler.first(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-first-skipna-false"></a>`pandas.api.typing.Resampler.first(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-first-skipna-true"></a>`pandas.api.typing.Resampler.first(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-resampler-interpolate"></a>

## [`pandas.api.typing.Resampler.interpolate`](../../reference/resampling.md#api-typing-resampler-interpolate)

- [ ] <a id="api-typing-resampler-interpolate-axis-columns"></a>`pandas.api.typing.Resampler.interpolate(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="api-typing-resampler-interpolate-axis-index"></a>`pandas.api.typing.Resampler.interpolate(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="api-typing-resampler-interpolate-axis-rows"></a>`pandas.api.typing.Resampler.interpolate(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="api-typing-resampler-interpolate-axis-0"></a>`pandas.api.typing.Resampler.interpolate(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="api-typing-resampler-interpolate-axis-1"></a>`pandas.api.typing.Resampler.interpolate(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="api-typing-resampler-interpolate-axis-none"></a>`pandas.api.typing.Resampler.interpolate(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="api-typing-resampler-interpolate-limit-area-inside"></a>`pandas.api.typing.Resampler.interpolate(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring, manual, manual list
- [ ] <a id="api-typing-resampler-interpolate-limit-area-outside"></a>`pandas.api.typing.Resampler.interpolate(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring, manual, manual list
- [ ] <a id="api-typing-resampler-interpolate-limit-area-none"></a>`pandas.api.typing.Resampler.interpolate(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. manual
- [ ] <a id="api-typing-resampler-interpolate-limit-direction-backward"></a>`pandas.api.typing.Resampler.interpolate(limit_direction='backward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual
- [ ] <a id="api-typing-resampler-interpolate-limit-direction-both"></a>`pandas.api.typing.Resampler.interpolate(limit_direction='both')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual
- [ ] <a id="api-typing-resampler-interpolate-limit-direction-forward"></a>`pandas.api.typing.Resampler.interpolate(limit_direction='forward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual
- [ ] <a id="api-typing-resampler-interpolate-method-akima"></a>`pandas.api.typing.Resampler.interpolate(method='akima')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-resampler-interpolate-method-barycentric"></a>`pandas.api.typing.Resampler.interpolate(method='barycentric')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-resampler-interpolate-method-cubic"></a>`pandas.api.typing.Resampler.interpolate(method='cubic')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-resampler-interpolate-method-cubicspline"></a>`pandas.api.typing.Resampler.interpolate(method='cubicspline')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-resampler-interpolate-method-from-derivatives"></a>`pandas.api.typing.Resampler.interpolate(method='from_derivatives')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list
- [ ] <a id="api-typing-resampler-interpolate-method-index"></a>`pandas.api.typing.Resampler.interpolate(method='index')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list
- [ ] <a id="api-typing-resampler-interpolate-method-krogh"></a>`pandas.api.typing.Resampler.interpolate(method='krogh')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list
- [ ] <a id="api-typing-resampler-interpolate-method-linear"></a>`pandas.api.typing.Resampler.interpolate(method='linear')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list
- [ ] <a id="api-typing-resampler-interpolate-method-nearest"></a>`pandas.api.typing.Resampler.interpolate(method='nearest')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list
- [ ] <a id="api-typing-resampler-interpolate-method-pad"></a>`pandas.api.typing.Resampler.interpolate(method='pad')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. manual list
- [ ] <a id="api-typing-resampler-interpolate-method-pchip"></a>`pandas.api.typing.Resampler.interpolate(method='pchip')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-resampler-interpolate-method-piecewise-polynomial"></a>`pandas.api.typing.Resampler.interpolate(method='piecewise_polynomial')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-resampler-interpolate-method-polynomial"></a>`pandas.api.typing.Resampler.interpolate(method='polynomial')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-resampler-interpolate-method-quadratic"></a>`pandas.api.typing.Resampler.interpolate(method='quadratic')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-resampler-interpolate-method-slinear"></a>`pandas.api.typing.Resampler.interpolate(method='slinear')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-resampler-interpolate-method-spline"></a>`pandas.api.typing.Resampler.interpolate(method='spline')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-resampler-interpolate-method-time"></a>`pandas.api.typing.Resampler.interpolate(method='time')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list
- [ ] <a id="api-typing-resampler-interpolate-method-values"></a>`pandas.api.typing.Resampler.interpolate(method='values')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-typing-resampler-interpolate-method-zero"></a>`pandas.api.typing.Resampler.interpolate(method='zero')` Assign observations to time bins by hand, including exact boundaries. Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-api-typing-resampler-last"></a>

## [`pandas.api.typing.Resampler.last`](../../reference/resampling.md#api-typing-resampler-last)

- [ ] <a id="api-typing-resampler-last-numeric-only-false"></a>`pandas.api.typing.Resampler.last(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-last-numeric-only-true"></a>`pandas.api.typing.Resampler.last(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-last-skipna-false"></a>`pandas.api.typing.Resampler.last(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-last-skipna-true"></a>`pandas.api.typing.Resampler.last(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-typing-resampler-max"></a>

## [`pandas.api.typing.Resampler.max`](../../reference/resampling.md#api-typing-resampler-max)

- [ ] <a id="api-typing-resampler-max-numeric-only-false"></a>`pandas.api.typing.Resampler.max(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-max-numeric-only-true"></a>`pandas.api.typing.Resampler.max(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-resampler-mean"></a>

## [`pandas.api.typing.Resampler.mean`](../../reference/resampling.md#api-typing-resampler-mean)

- [ ] <a id="api-typing-resampler-mean-numeric-only-false"></a>`pandas.api.typing.Resampler.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-mean-numeric-only-true"></a>`pandas.api.typing.Resampler.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-resampler-median"></a>

## [`pandas.api.typing.Resampler.median`](../../reference/resampling.md#api-typing-resampler-median)

- [ ] <a id="api-typing-resampler-median-numeric-only-false"></a>`pandas.api.typing.Resampler.median(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-median-numeric-only-true"></a>`pandas.api.typing.Resampler.median(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-resampler-min"></a>

## [`pandas.api.typing.Resampler.min`](../../reference/resampling.md#api-typing-resampler-min)

- [ ] <a id="api-typing-resampler-min-numeric-only-false"></a>`pandas.api.typing.Resampler.min(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-min-numeric-only-true"></a>`pandas.api.typing.Resampler.min(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-resampler-prod"></a>

## [`pandas.api.typing.Resampler.prod`](../../reference/resampling.md#api-typing-resampler-prod)

- [ ] <a id="api-typing-resampler-prod-numeric-only-false"></a>`pandas.api.typing.Resampler.prod(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-prod-numeric-only-true"></a>`pandas.api.typing.Resampler.prod(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-resampler-sem"></a>

## [`pandas.api.typing.Resampler.sem`](../../reference/resampling.md#api-typing-resampler-sem)

- [ ] <a id="api-typing-resampler-sem-numeric-only-false"></a>`pandas.api.typing.Resampler.sem(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-sem-numeric-only-true"></a>`pandas.api.typing.Resampler.sem(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-resampler-std"></a>

## [`pandas.api.typing.Resampler.std`](../../reference/resampling.md#api-typing-resampler-std)

- [ ] <a id="api-typing-resampler-std-numeric-only-false"></a>`pandas.api.typing.Resampler.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-std-numeric-only-true"></a>`pandas.api.typing.Resampler.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-resampler-sum"></a>

## [`pandas.api.typing.Resampler.sum`](../../reference/resampling.md#api-typing-resampler-sum)

- [ ] <a id="api-typing-resampler-sum-numeric-only-false"></a>`pandas.api.typing.Resampler.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-sum-numeric-only-true"></a>`pandas.api.typing.Resampler.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-resampler-var"></a>

## [`pandas.api.typing.Resampler.var`](../../reference/resampling.md#api-typing-resampler-var)

- [ ] <a id="api-typing-resampler-var-numeric-only-false"></a>`pandas.api.typing.Resampler.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-resampler-var-numeric-only-true"></a>`pandas.api.typing.Resampler.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
