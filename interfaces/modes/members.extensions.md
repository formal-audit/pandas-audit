# Parameter choices for Other members in extensions

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[api.extensions.ExtensionArray._accumulate](#section-pandas-api-extensions-extensionarray-accumulate) · [api.extensions.ExtensionArray._formatter](#section-pandas-api-extensions-extensionarray-formatter) · [api.extensions.ExtensionArray._from_sequence](#section-pandas-api-extensions-extensionarray-from-sequence) · [api.extensions.ExtensionArray._from_sequence_of_strings](#section-pandas-api-extensions-extensionarray-from-sequence-of-strings) · [api.extensions.ExtensionArray._hash_pandas_object](#section-pandas-api-extensions-extensionarray-hash-pandas-object) · [api.extensions.ExtensionArray._pad_or_backfill](#section-pandas-api-extensions-extensionarray-pad-or-backfill) · [api.extensions.ExtensionArray._reduce](#section-pandas-api-extensions-extensionarray-reduce) · [api.extensions.ExtensionArray.argmax](#section-pandas-api-extensions-extensionarray-argmax) · [api.extensions.ExtensionArray.argmin](#section-pandas-api-extensions-extensionarray-argmin) · [api.extensions.ExtensionArray.argsort](#section-pandas-api-extensions-extensionarray-argsort) · [api.extensions.ExtensionArray.astype](#section-pandas-api-extensions-extensionarray-astype) · [api.extensions.ExtensionArray.duplicated](#section-pandas-api-extensions-extensionarray-duplicated) · [api.extensions.ExtensionArray.factorize](#section-pandas-api-extensions-extensionarray-factorize) · [api.extensions.ExtensionArray.fillna](#section-pandas-api-extensions-extensionarray-fillna) · [api.extensions.ExtensionArray.interpolate](#section-pandas-api-extensions-extensionarray-interpolate) · [api.extensions.ExtensionArray.map](#section-pandas-api-extensions-extensionarray-map) · [api.extensions.ExtensionArray.ravel](#section-pandas-api-extensions-extensionarray-ravel) · [api.extensions.ExtensionArray.searchsorted](#section-pandas-api-extensions-extensionarray-searchsorted) · [api.extensions.ExtensionArray.sort](#section-pandas-api-extensions-extensionarray-sort) · [api.extensions.ExtensionArray.take](#section-pandas-api-extensions-extensionarray-take) · [api.extensions.ExtensionArray.to_numpy](#section-pandas-api-extensions-extensionarray-to-numpy) · [api.extensions.ExtensionArray.value_counts](#section-pandas-api-extensions-extensionarray-value-counts) · [arrays.NumpyExtensionArray.__array__](#section-pandas-arrays-numpyextensionarray-array) · [arrays.NumpyExtensionArray._accumulate](#section-pandas-arrays-numpyextensionarray-accumulate) · [arrays.NumpyExtensionArray._formatter](#section-pandas-arrays-numpyextensionarray-formatter) · [arrays.NumpyExtensionArray._from_sequence](#section-pandas-arrays-numpyextensionarray-from-sequence) · [arrays.NumpyExtensionArray._from_sequence_of_strings](#section-pandas-arrays-numpyextensionarray-from-sequence-of-strings) · [arrays.NumpyExtensionArray._hash_pandas_object](#section-pandas-arrays-numpyextensionarray-hash-pandas-object) · [arrays.NumpyExtensionArray._pad_or_backfill](#section-pandas-arrays-numpyextensionarray-pad-or-backfill) · [arrays.NumpyExtensionArray._reduce](#section-pandas-arrays-numpyextensionarray-reduce) · [arrays.NumpyExtensionArray.all](#section-pandas-arrays-numpyextensionarray-all) · [arrays.NumpyExtensionArray.any](#section-pandas-arrays-numpyextensionarray-any) · [arrays.NumpyExtensionArray.argmax](#section-pandas-arrays-numpyextensionarray-argmax) · [arrays.NumpyExtensionArray.argmin](#section-pandas-arrays-numpyextensionarray-argmin) · [arrays.NumpyExtensionArray.argsort](#section-pandas-arrays-numpyextensionarray-argsort) · [arrays.NumpyExtensionArray.astype](#section-pandas-arrays-numpyextensionarray-astype) · [arrays.NumpyExtensionArray.duplicated](#section-pandas-arrays-numpyextensionarray-duplicated) · [arrays.NumpyExtensionArray.factorize](#section-pandas-arrays-numpyextensionarray-factorize) · [arrays.NumpyExtensionArray.fillna](#section-pandas-arrays-numpyextensionarray-fillna) · [arrays.NumpyExtensionArray.interpolate](#section-pandas-arrays-numpyextensionarray-interpolate) · [arrays.NumpyExtensionArray.kurt](#section-pandas-arrays-numpyextensionarray-kurt) · [arrays.NumpyExtensionArray.map](#section-pandas-arrays-numpyextensionarray-map) · [arrays.NumpyExtensionArray.max](#section-pandas-arrays-numpyextensionarray-max) · [arrays.NumpyExtensionArray.mean](#section-pandas-arrays-numpyextensionarray-mean) · [arrays.NumpyExtensionArray.median](#section-pandas-arrays-numpyextensionarray-median) · [arrays.NumpyExtensionArray.min](#section-pandas-arrays-numpyextensionarray-min) · [arrays.NumpyExtensionArray.prod](#section-pandas-arrays-numpyextensionarray-prod) · [arrays.NumpyExtensionArray.searchsorted](#section-pandas-arrays-numpyextensionarray-searchsorted) · [arrays.NumpyExtensionArray.sem](#section-pandas-arrays-numpyextensionarray-sem) · [arrays.NumpyExtensionArray.skew](#section-pandas-arrays-numpyextensionarray-skew) · [arrays.NumpyExtensionArray.sort](#section-pandas-arrays-numpyextensionarray-sort) · [arrays.NumpyExtensionArray.std](#section-pandas-arrays-numpyextensionarray-std) · [arrays.NumpyExtensionArray.sum](#section-pandas-arrays-numpyextensionarray-sum) · [arrays.NumpyExtensionArray.take](#section-pandas-arrays-numpyextensionarray-take) · [arrays.NumpyExtensionArray.to_numpy](#section-pandas-arrays-numpyextensionarray-to-numpy) · [arrays.NumpyExtensionArray.value_counts](#section-pandas-arrays-numpyextensionarray-value-counts) · [arrays.NumpyExtensionArray.var](#section-pandas-arrays-numpyextensionarray-var)

<a id="section-pandas-api-extensions-extensionarray-accumulate"></a>

## [`pandas.api.extensions.ExtensionArray._accumulate`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-accumulate)

- [ ] <a id="api-extensions-extensionarray-accumulate-skipna-false"></a>`pandas.api.extensions.ExtensionArray._accumulate(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-accumulate-skipna-true"></a>`pandas.api.extensions.ExtensionArray._accumulate(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-extensions-extensionarray-formatter"></a>

## [`pandas.api.extensions.ExtensionArray._formatter`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-formatter)

- [ ] <a id="api-extensions-extensionarray-formatter-boxed-false"></a>`pandas.api.extensions.ExtensionArray._formatter(boxed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-formatter-boxed-true"></a>`pandas.api.extensions.ExtensionArray._formatter(boxed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-api-extensions-extensionarray-from-sequence"></a>

## [`pandas.api.extensions.ExtensionArray._from_sequence`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-from-sequence)

- [ ] <a id="api-extensions-extensionarray-from-sequence-copy-false"></a>`pandas.api.extensions.ExtensionArray._from_sequence(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-from-sequence-copy-true"></a>`pandas.api.extensions.ExtensionArray._from_sequence(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-api-extensions-extensionarray-from-sequence-of-strings"></a>

## [`pandas.api.extensions.ExtensionArray._from_sequence_of_strings`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-from-sequence-of-strings)

- [ ] <a id="api-extensions-extensionarray-from-sequence-of-strings-copy-false"></a>`pandas.api.extensions.ExtensionArray._from_sequence_of_strings(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-from-sequence-of-strings-copy-true"></a>`pandas.api.extensions.ExtensionArray._from_sequence_of_strings(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-api-extensions-extensionarray-hash-pandas-object"></a>

## [`pandas.api.extensions.ExtensionArray._hash_pandas_object`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-hash-pandas-object)

- [ ] <a id="api-extensions-extensionarray-hash-pandas-object-categorize-false"></a>`pandas.api.extensions.ExtensionArray._hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-extensions-extensionarray-hash-pandas-object-categorize-true"></a>`pandas.api.extensions.ExtensionArray._hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual

<a id="section-pandas-api-extensions-extensionarray-pad-or-backfill"></a>

## [`pandas.api.extensions.ExtensionArray._pad_or_backfill`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-pad-or-backfill)

- [ ] <a id="api-extensions-extensionarray-pad-or-backfill-copy-false"></a>`pandas.api.extensions.ExtensionArray._pad_or_backfill(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-pad-or-backfill-copy-true"></a>`pandas.api.extensions.ExtensionArray._pad_or_backfill(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-pad-or-backfill-limit-area-inside"></a>`pandas.api.extensions.ExtensionArray._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual
- [ ] <a id="api-extensions-extensionarray-pad-or-backfill-limit-area-outside"></a>`pandas.api.extensions.ExtensionArray._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual
- [ ] <a id="api-extensions-extensionarray-pad-or-backfill-limit-area-none"></a>`pandas.api.extensions.ExtensionArray._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="api-extensions-extensionarray-pad-or-backfill-method-backfill"></a>`pandas.api.extensions.ExtensionArray._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation, manual
- [ ] <a id="api-extensions-extensionarray-pad-or-backfill-method-bfill"></a>`pandas.api.extensions.ExtensionArray._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation, manual
- [ ] <a id="api-extensions-extensionarray-pad-or-backfill-method-ffill"></a>`pandas.api.extensions.ExtensionArray._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation, manual
- [ ] <a id="api-extensions-extensionarray-pad-or-backfill-method-pad"></a>`pandas.api.extensions.ExtensionArray._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation, manual

<a id="section-pandas-api-extensions-extensionarray-reduce"></a>

## [`pandas.api.extensions.ExtensionArray._reduce`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-reduce)

- [ ] <a id="api-extensions-extensionarray-reduce-keepdims-false"></a>`pandas.api.extensions.ExtensionArray._reduce(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-reduce-keepdims-true"></a>`pandas.api.extensions.ExtensionArray._reduce(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-reduce-skipna-false"></a>`pandas.api.extensions.ExtensionArray._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-reduce-skipna-true"></a>`pandas.api.extensions.ExtensionArray._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-api-extensions-extensionarray-argmax"></a>

## [`pandas.api.extensions.ExtensionArray.argmax`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-argmax)

- [ ] <a id="api-extensions-extensionarray-argmax-skipna-false"></a>`pandas.api.extensions.ExtensionArray.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="api-extensions-extensionarray-argmax-skipna-true"></a>`pandas.api.extensions.ExtensionArray.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-api-extensions-extensionarray-argmin"></a>

## [`pandas.api.extensions.ExtensionArray.argmin`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-argmin)

- [ ] <a id="api-extensions-extensionarray-argmin-skipna-false"></a>`pandas.api.extensions.ExtensionArray.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="api-extensions-extensionarray-argmin-skipna-true"></a>`pandas.api.extensions.ExtensionArray.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-api-extensions-extensionarray-argsort"></a>

## [`pandas.api.extensions.ExtensionArray.argsort`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-argsort)

- [ ] <a id="api-extensions-extensionarray-argsort-ascending-false"></a>`pandas.api.extensions.ExtensionArray.argsort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-argsort-ascending-true"></a>`pandas.api.extensions.ExtensionArray.argsort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-argsort-kind-heapsort"></a>`pandas.api.extensions.ExtensionArray.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, manual
- [ ] <a id="api-extensions-extensionarray-argsort-kind-mergesort"></a>`pandas.api.extensions.ExtensionArray.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, manual
- [ ] <a id="api-extensions-extensionarray-argsort-kind-quicksort"></a>`pandas.api.extensions.ExtensionArray.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, manual
- [ ] <a id="api-extensions-extensionarray-argsort-kind-stable"></a>`pandas.api.extensions.ExtensionArray.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, manual
- [ ] <a id="api-extensions-extensionarray-argsort-na-position-first"></a>`pandas.api.extensions.ExtensionArray.argsort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring, manual
- [ ] <a id="api-extensions-extensionarray-argsort-na-position-last"></a>`pandas.api.extensions.ExtensionArray.argsort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring, manual

<a id="section-pandas-api-extensions-extensionarray-astype"></a>

## [`pandas.api.extensions.ExtensionArray.astype`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-astype)

- [ ] <a id="api-extensions-extensionarray-astype-copy-false"></a>`pandas.api.extensions.ExtensionArray.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, declaration, manual
- [ ] <a id="api-extensions-extensionarray-astype-copy-true"></a>`pandas.api.extensions.ExtensionArray.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, declaration, manual

<a id="section-pandas-api-extensions-extensionarray-duplicated"></a>

## [`pandas.api.extensions.ExtensionArray.duplicated`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-duplicated)

- [ ] <a id="api-extensions-extensionarray-duplicated-keep-first"></a>`pandas.api.extensions.ExtensionArray.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="api-extensions-extensionarray-duplicated-keep-last"></a>`pandas.api.extensions.ExtensionArray.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="api-extensions-extensionarray-duplicated-keep-false"></a>`pandas.api.extensions.ExtensionArray.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual

<a id="section-pandas-api-extensions-extensionarray-factorize"></a>

## [`pandas.api.extensions.ExtensionArray.factorize`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-factorize)

- [ ] <a id="api-extensions-extensionarray-factorize-use-na-sentinel-false"></a>`pandas.api.extensions.ExtensionArray.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-factorize-use-na-sentinel-true"></a>`pandas.api.extensions.ExtensionArray.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default, manual

<a id="section-pandas-api-extensions-extensionarray-fillna"></a>

## [`pandas.api.extensions.ExtensionArray.fillna`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-fillna)

- [ ] <a id="api-extensions-extensionarray-fillna-copy-false"></a>`pandas.api.extensions.ExtensionArray.fillna(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-fillna-copy-true"></a>`pandas.api.extensions.ExtensionArray.fillna(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-api-extensions-extensionarray-interpolate"></a>

## [`pandas.api.extensions.ExtensionArray.interpolate`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-interpolate)

- [ ] <a id="api-extensions-extensionarray-interpolate-copy-false"></a>`pandas.api.extensions.ExtensionArray.interpolate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="api-extensions-extensionarray-interpolate-copy-true"></a>`pandas.api.extensions.ExtensionArray.interpolate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="api-extensions-extensionarray-interpolate-limit-area-inside"></a>`pandas.api.extensions.ExtensionArray.interpolate(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring, manual
- [ ] <a id="api-extensions-extensionarray-interpolate-limit-area-outside"></a>`pandas.api.extensions.ExtensionArray.interpolate(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring, manual
- [ ] <a id="api-extensions-extensionarray-interpolate-limit-direction-backward"></a>`pandas.api.extensions.ExtensionArray.interpolate(limit_direction='backward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring, manual
- [ ] <a id="api-extensions-extensionarray-interpolate-limit-direction-both"></a>`pandas.api.extensions.ExtensionArray.interpolate(limit_direction='both')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring, manual
- [ ] <a id="api-extensions-extensionarray-interpolate-limit-direction-forward"></a>`pandas.api.extensions.ExtensionArray.interpolate(limit_direction='forward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring, manual
- [ ] <a id="api-extensions-extensionarray-interpolate-method-akima"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-barycentric"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-cubic"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-cubicspline"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-from-derivatives"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-index"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-krogh"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-linear"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-nearest"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-pchip"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-piecewise-polynomial"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-polynomial"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-quadratic"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-slinear"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-spline"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-time"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-values"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="api-extensions-extensionarray-interpolate-method-zero"></a>`pandas.api.extensions.ExtensionArray.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-api-extensions-extensionarray-map"></a>

## [`pandas.api.extensions.ExtensionArray.map`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-map)

- [ ] <a id="api-extensions-extensionarray-map-na-action-ignore"></a>`pandas.api.extensions.ExtensionArray.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="api-extensions-extensionarray-map-na-action-none"></a>`pandas.api.extensions.ExtensionArray.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-api-extensions-extensionarray-ravel"></a>

## [`pandas.api.extensions.ExtensionArray.ravel`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-ravel)

- [ ] <a id="api-extensions-extensionarray-ravel-order-a"></a>`pandas.api.extensions.ExtensionArray.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation, manual
- [ ] <a id="api-extensions-extensionarray-ravel-order-c"></a>`pandas.api.extensions.ExtensionArray.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation, manual
- [ ] <a id="api-extensions-extensionarray-ravel-order-f"></a>`pandas.api.extensions.ExtensionArray.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation, manual
- [ ] <a id="api-extensions-extensionarray-ravel-order-k"></a>`pandas.api.extensions.ExtensionArray.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation, manual
- [ ] <a id="api-extensions-extensionarray-ravel-order-none"></a>`pandas.api.extensions.ExtensionArray.ravel(order=None)` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring, manual

<a id="section-pandas-api-extensions-extensionarray-searchsorted"></a>

## [`pandas.api.extensions.ExtensionArray.searchsorted`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-searchsorted)

- [ ] <a id="api-extensions-extensionarray-searchsorted-side-left"></a>`pandas.api.extensions.ExtensionArray.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, manual
- [ ] <a id="api-extensions-extensionarray-searchsorted-side-right"></a>`pandas.api.extensions.ExtensionArray.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, manual

<a id="section-pandas-api-extensions-extensionarray-sort"></a>

## [`pandas.api.extensions.ExtensionArray.sort`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-sort)

- [ ] <a id="api-extensions-extensionarray-sort-ascending-false"></a>`pandas.api.extensions.ExtensionArray.sort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-sort-ascending-true"></a>`pandas.api.extensions.ExtensionArray.sort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-sort-kind-heapsort"></a>`pandas.api.extensions.ExtensionArray.sort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, manual
- [ ] <a id="api-extensions-extensionarray-sort-kind-mergesort"></a>`pandas.api.extensions.ExtensionArray.sort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, manual
- [ ] <a id="api-extensions-extensionarray-sort-kind-quicksort"></a>`pandas.api.extensions.ExtensionArray.sort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, manual
- [ ] <a id="api-extensions-extensionarray-sort-kind-stable"></a>`pandas.api.extensions.ExtensionArray.sort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, manual
- [ ] <a id="api-extensions-extensionarray-sort-na-position-first"></a>`pandas.api.extensions.ExtensionArray.sort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring, manual
- [ ] <a id="api-extensions-extensionarray-sort-na-position-last"></a>`pandas.api.extensions.ExtensionArray.sort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring, manual

<a id="section-pandas-api-extensions-extensionarray-take"></a>

## [`pandas.api.extensions.ExtensionArray.take`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-take)

- [ ] <a id="api-extensions-extensionarray-take-allow-fill-false"></a>`pandas.api.extensions.ExtensionArray.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default, manual
- [ ] <a id="api-extensions-extensionarray-take-allow-fill-true"></a>`pandas.api.extensions.ExtensionArray.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default, manual

<a id="section-pandas-api-extensions-extensionarray-to-numpy"></a>

## [`pandas.api.extensions.ExtensionArray.to_numpy`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-to-numpy)

- [ ] <a id="api-extensions-extensionarray-to-numpy-copy-false"></a>`pandas.api.extensions.ExtensionArray.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="api-extensions-extensionarray-to-numpy-copy-true"></a>`pandas.api.extensions.ExtensionArray.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-api-extensions-extensionarray-value-counts"></a>

## [`pandas.api.extensions.ExtensionArray.value_counts`](../../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-value-counts)

- [ ] <a id="api-extensions-extensionarray-value-counts-dropna-false"></a>`pandas.api.extensions.ExtensionArray.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="api-extensions-extensionarray-value-counts-dropna-true"></a>`pandas.api.extensions.ExtensionArray.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-array"></a>

## [`pandas.arrays.NumpyExtensionArray.__array__`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-array)

- [ ] <a id="arrays-numpyextensionarray-array-copy-false"></a>`pandas.arrays.NumpyExtensionArray.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-numpyextensionarray-array-copy-none"></a>`pandas.arrays.NumpyExtensionArray.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-numpyextensionarray-array-copy-true"></a>`pandas.arrays.NumpyExtensionArray.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-arrays-numpyextensionarray-accumulate"></a>

## [`pandas.arrays.NumpyExtensionArray._accumulate`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-accumulate)

- [ ] <a id="arrays-numpyextensionarray-accumulate-skipna-false"></a>`pandas.arrays.NumpyExtensionArray._accumulate(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-accumulate-skipna-true"></a>`pandas.arrays.NumpyExtensionArray._accumulate(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-formatter"></a>

## [`pandas.arrays.NumpyExtensionArray._formatter`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-formatter)

- [ ] <a id="arrays-numpyextensionarray-formatter-boxed-false"></a>`pandas.arrays.NumpyExtensionArray._formatter(boxed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-formatter-boxed-true"></a>`pandas.arrays.NumpyExtensionArray._formatter(boxed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-from-sequence"></a>

## [`pandas.arrays.NumpyExtensionArray._from_sequence`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-from-sequence)

- [ ] <a id="arrays-numpyextensionarray-from-sequence-copy-false"></a>`pandas.arrays.NumpyExtensionArray._from_sequence(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-from-sequence-copy-true"></a>`pandas.arrays.NumpyExtensionArray._from_sequence(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-from-sequence-of-strings"></a>

## [`pandas.arrays.NumpyExtensionArray._from_sequence_of_strings`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-from-sequence-of-strings)

- [ ] <a id="arrays-numpyextensionarray-from-sequence-of-strings-copy-false"></a>`pandas.arrays.NumpyExtensionArray._from_sequence_of_strings(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-from-sequence-of-strings-copy-true"></a>`pandas.arrays.NumpyExtensionArray._from_sequence_of_strings(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-hash-pandas-object"></a>

## [`pandas.arrays.NumpyExtensionArray._hash_pandas_object`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-hash-pandas-object)

- [ ] <a id="arrays-numpyextensionarray-hash-pandas-object-categorize-false"></a>`pandas.arrays.NumpyExtensionArray._hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-numpyextensionarray-hash-pandas-object-categorize-true"></a>`pandas.arrays.NumpyExtensionArray._hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-numpyextensionarray-pad-or-backfill"></a>

## [`pandas.arrays.NumpyExtensionArray._pad_or_backfill`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-pad-or-backfill)

- [ ] <a id="arrays-numpyextensionarray-pad-or-backfill-copy-false"></a>`pandas.arrays.NumpyExtensionArray._pad_or_backfill(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-pad-or-backfill-copy-true"></a>`pandas.arrays.NumpyExtensionArray._pad_or_backfill(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-pad-or-backfill-limit-area-inside"></a>`pandas.arrays.NumpyExtensionArray._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-numpyextensionarray-pad-or-backfill-limit-area-outside"></a>`pandas.arrays.NumpyExtensionArray._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-numpyextensionarray-pad-or-backfill-limit-area-none"></a>`pandas.arrays.NumpyExtensionArray._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-numpyextensionarray-pad-or-backfill-method-backfill"></a>`pandas.arrays.NumpyExtensionArray._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-numpyextensionarray-pad-or-backfill-method-bfill"></a>`pandas.arrays.NumpyExtensionArray._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-numpyextensionarray-pad-or-backfill-method-ffill"></a>`pandas.arrays.NumpyExtensionArray._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-numpyextensionarray-pad-or-backfill-method-pad"></a>`pandas.arrays.NumpyExtensionArray._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-arrays-numpyextensionarray-reduce"></a>

## [`pandas.arrays.NumpyExtensionArray._reduce`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-reduce-2)

- [ ] <a id="arrays-numpyextensionarray-reduce-keepdims-false"></a>`pandas.arrays.NumpyExtensionArray._reduce(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-reduce-keepdims-true"></a>`pandas.arrays.NumpyExtensionArray._reduce(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-reduce-skipna-false"></a>`pandas.arrays.NumpyExtensionArray._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-reduce-skipna-true"></a>`pandas.arrays.NumpyExtensionArray._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-all"></a>

## [`pandas.arrays.NumpyExtensionArray.all`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-all)

- [ ] <a id="arrays-numpyextensionarray-all-keepdims-false"></a>`pandas.arrays.NumpyExtensionArray.all(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-all-keepdims-true"></a>`pandas.arrays.NumpyExtensionArray.all(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-all-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.all(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-all-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.all(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-any"></a>

## [`pandas.arrays.NumpyExtensionArray.any`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-any)

- [ ] <a id="arrays-numpyextensionarray-any-keepdims-false"></a>`pandas.arrays.NumpyExtensionArray.any(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-any-keepdims-true"></a>`pandas.arrays.NumpyExtensionArray.any(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-any-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.any(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-any-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.any(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-argmax"></a>

## [`pandas.arrays.NumpyExtensionArray.argmax`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-argmax)

- [ ] <a id="arrays-numpyextensionarray-argmax-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-argmax-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-argmin"></a>

## [`pandas.arrays.NumpyExtensionArray.argmin`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-argmin)

- [ ] <a id="arrays-numpyextensionarray-argmin-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-argmin-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-argsort"></a>

## [`pandas.arrays.NumpyExtensionArray.argsort`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-argsort)

- [ ] <a id="arrays-numpyextensionarray-argsort-ascending-false"></a>`pandas.arrays.NumpyExtensionArray.argsort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-argsort-ascending-true"></a>`pandas.arrays.NumpyExtensionArray.argsort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-argsort-kind-heapsort"></a>`pandas.arrays.NumpyExtensionArray.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-numpyextensionarray-argsort-kind-mergesort"></a>`pandas.arrays.NumpyExtensionArray.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-numpyextensionarray-argsort-kind-quicksort"></a>`pandas.arrays.NumpyExtensionArray.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-numpyextensionarray-argsort-kind-stable"></a>`pandas.arrays.NumpyExtensionArray.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-numpyextensionarray-argsort-na-position-first"></a>`pandas.arrays.NumpyExtensionArray.argsort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-numpyextensionarray-argsort-na-position-last"></a>`pandas.arrays.NumpyExtensionArray.argsort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-numpyextensionarray-astype"></a>

## [`pandas.arrays.NumpyExtensionArray.astype`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-astype)

- [ ] <a id="arrays-numpyextensionarray-astype-copy-false"></a>`pandas.arrays.NumpyExtensionArray.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-astype-copy-true"></a>`pandas.arrays.NumpyExtensionArray.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-duplicated"></a>

## [`pandas.arrays.NumpyExtensionArray.duplicated`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-duplicated)

- [ ] <a id="arrays-numpyextensionarray-duplicated-keep-first"></a>`pandas.arrays.NumpyExtensionArray.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-numpyextensionarray-duplicated-keep-last"></a>`pandas.arrays.NumpyExtensionArray.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-numpyextensionarray-duplicated-keep-false"></a>`pandas.arrays.NumpyExtensionArray.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-arrays-numpyextensionarray-factorize"></a>

## [`pandas.arrays.NumpyExtensionArray.factorize`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-factorize)

- [ ] <a id="arrays-numpyextensionarray-factorize-use-na-sentinel-false"></a>`pandas.arrays.NumpyExtensionArray.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-factorize-use-na-sentinel-true"></a>`pandas.arrays.NumpyExtensionArray.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-fillna"></a>

## [`pandas.arrays.NumpyExtensionArray.fillna`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-fillna)

- [ ] <a id="arrays-numpyextensionarray-fillna-copy-false"></a>`pandas.arrays.NumpyExtensionArray.fillna(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-fillna-copy-true"></a>`pandas.arrays.NumpyExtensionArray.fillna(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-interpolate"></a>

## [`pandas.arrays.NumpyExtensionArray.interpolate`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-interpolate)

- [ ] <a id="arrays-numpyextensionarray-interpolate-copy-false"></a>`pandas.arrays.NumpyExtensionArray.interpolate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-copy-true"></a>`pandas.arrays.NumpyExtensionArray.interpolate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-akima"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-barycentric"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-cubic"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-cubicspline"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-from-derivatives"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-index"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-krogh"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-linear"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-nearest"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-pchip"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-piecewise-polynomial"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-polynomial"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-quadratic"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-slinear"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-spline"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-time"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-values"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-numpyextensionarray-interpolate-method-zero"></a>`pandas.arrays.NumpyExtensionArray.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-arrays-numpyextensionarray-kurt"></a>

## [`pandas.arrays.NumpyExtensionArray.kurt`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-kurt)

- [ ] <a id="arrays-numpyextensionarray-kurt-keepdims-false"></a>`pandas.arrays.NumpyExtensionArray.kurt(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-kurt-keepdims-true"></a>`pandas.arrays.NumpyExtensionArray.kurt(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-kurt-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.kurt(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-kurt-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.kurt(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-map"></a>

## [`pandas.arrays.NumpyExtensionArray.map`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-map)

- [ ] <a id="arrays-numpyextensionarray-map-na-action-ignore"></a>`pandas.arrays.NumpyExtensionArray.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="arrays-numpyextensionarray-map-na-action-none"></a>`pandas.arrays.NumpyExtensionArray.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-arrays-numpyextensionarray-max"></a>

## [`pandas.arrays.NumpyExtensionArray.max`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-max)

- [ ] <a id="arrays-numpyextensionarray-max-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-max-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-mean"></a>

## [`pandas.arrays.NumpyExtensionArray.mean`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-mean)

- [ ] <a id="arrays-numpyextensionarray-mean-keepdims-false"></a>`pandas.arrays.NumpyExtensionArray.mean(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-mean-keepdims-true"></a>`pandas.arrays.NumpyExtensionArray.mean(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-mean-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-mean-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-median"></a>

## [`pandas.arrays.NumpyExtensionArray.median`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-median)

- [ ] <a id="arrays-numpyextensionarray-median-keepdims-false"></a>`pandas.arrays.NumpyExtensionArray.median(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-median-keepdims-true"></a>`pandas.arrays.NumpyExtensionArray.median(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-median-overwrite-input-false"></a>`pandas.arrays.NumpyExtensionArray.median(overwrite_input=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-median-overwrite-input-true"></a>`pandas.arrays.NumpyExtensionArray.median(overwrite_input=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-median-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-median-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-min"></a>

## [`pandas.arrays.NumpyExtensionArray.min`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-min)

- [ ] <a id="arrays-numpyextensionarray-min-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-min-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-prod"></a>

## [`pandas.arrays.NumpyExtensionArray.prod`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-prod)

- [ ] <a id="arrays-numpyextensionarray-prod-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.prod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-prod-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.prod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-searchsorted"></a>

## [`pandas.arrays.NumpyExtensionArray.searchsorted`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-searchsorted)

- [ ] <a id="arrays-numpyextensionarray-searchsorted-side-left"></a>`pandas.arrays.NumpyExtensionArray.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="arrays-numpyextensionarray-searchsorted-side-right"></a>`pandas.arrays.NumpyExtensionArray.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-arrays-numpyextensionarray-sem"></a>

## [`pandas.arrays.NumpyExtensionArray.sem`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-sem)

- [ ] <a id="arrays-numpyextensionarray-sem-keepdims-false"></a>`pandas.arrays.NumpyExtensionArray.sem(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-sem-keepdims-true"></a>`pandas.arrays.NumpyExtensionArray.sem(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-sem-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.sem(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-sem-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.sem(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-skew"></a>

## [`pandas.arrays.NumpyExtensionArray.skew`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-skew)

- [ ] <a id="arrays-numpyextensionarray-skew-keepdims-false"></a>`pandas.arrays.NumpyExtensionArray.skew(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-skew-keepdims-true"></a>`pandas.arrays.NumpyExtensionArray.skew(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-skew-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.skew(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-skew-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.skew(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-sort"></a>

## [`pandas.arrays.NumpyExtensionArray.sort`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-sort)

- [ ] <a id="arrays-numpyextensionarray-sort-ascending-false"></a>`pandas.arrays.NumpyExtensionArray.sort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-sort-ascending-true"></a>`pandas.arrays.NumpyExtensionArray.sort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-sort-kind-heapsort"></a>`pandas.arrays.NumpyExtensionArray.sort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-numpyextensionarray-sort-kind-mergesort"></a>`pandas.arrays.NumpyExtensionArray.sort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-numpyextensionarray-sort-kind-quicksort"></a>`pandas.arrays.NumpyExtensionArray.sort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-numpyextensionarray-sort-kind-stable"></a>`pandas.arrays.NumpyExtensionArray.sort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-numpyextensionarray-sort-na-position-first"></a>`pandas.arrays.NumpyExtensionArray.sort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-numpyextensionarray-sort-na-position-last"></a>`pandas.arrays.NumpyExtensionArray.sort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-numpyextensionarray-std"></a>

## [`pandas.arrays.NumpyExtensionArray.std`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-std)

- [ ] <a id="arrays-numpyextensionarray-std-keepdims-false"></a>`pandas.arrays.NumpyExtensionArray.std(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-std-keepdims-true"></a>`pandas.arrays.NumpyExtensionArray.std(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-std-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-std-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-sum"></a>

## [`pandas.arrays.NumpyExtensionArray.sum`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-sum)

- [ ] <a id="arrays-numpyextensionarray-sum-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.sum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-sum-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.sum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-take"></a>

## [`pandas.arrays.NumpyExtensionArray.take`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-take)

- [ ] <a id="arrays-numpyextensionarray-take-allow-fill-false"></a>`pandas.arrays.NumpyExtensionArray.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-take-allow-fill-true"></a>`pandas.arrays.NumpyExtensionArray.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-to-numpy"></a>

## [`pandas.arrays.NumpyExtensionArray.to_numpy`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-to-numpy)

- [ ] <a id="arrays-numpyextensionarray-to-numpy-copy-false"></a>`pandas.arrays.NumpyExtensionArray.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-to-numpy-copy-true"></a>`pandas.arrays.NumpyExtensionArray.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-value-counts"></a>

## [`pandas.arrays.NumpyExtensionArray.value_counts`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-value-counts)

- [ ] <a id="arrays-numpyextensionarray-value-counts-dropna-false"></a>`pandas.arrays.NumpyExtensionArray.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-value-counts-dropna-true"></a>`pandas.arrays.NumpyExtensionArray.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-arrays-numpyextensionarray-var"></a>

## [`pandas.arrays.NumpyExtensionArray.var`](../../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-var)

- [ ] <a id="arrays-numpyextensionarray-var-keepdims-false"></a>`pandas.arrays.NumpyExtensionArray.var(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-var-keepdims-true"></a>`pandas.arrays.NumpyExtensionArray.var(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-var-skipna-false"></a>`pandas.arrays.NumpyExtensionArray.var(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-numpyextensionarray-var-skipna-true"></a>`pandas.arrays.NumpyExtensionArray.var(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
