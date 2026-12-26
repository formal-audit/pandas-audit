# Parameter choices for Other members in arrays

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

<a id="section-pandas-categorical-accumulate"></a>

## [`pandas.Categorical._accumulate`](../../objects/pandas/Categorical.md#categorical-accumulate)

- [ ] <a id="categorical-accumulate-skipna-false"></a>`pandas.Categorical._accumulate(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="categorical-accumulate-skipna-true"></a>`pandas.Categorical._accumulate(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-categorical-formatter"></a>

## [`pandas.Categorical._formatter`](../../objects/pandas/Categorical.md#categorical-formatter)

- [ ] <a id="categorical-formatter-boxed-false"></a>`pandas.Categorical._formatter(boxed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="categorical-formatter-boxed-true"></a>`pandas.Categorical._formatter(boxed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-categorical-from-sequence"></a>

## [`pandas.Categorical._from_sequence`](../../objects/pandas/Categorical.md#categorical-from-sequence)

- [ ] <a id="categorical-from-sequence-copy-false"></a>`pandas.Categorical._from_sequence(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="categorical-from-sequence-copy-true"></a>`pandas.Categorical._from_sequence(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-categorical-from-sequence-of-strings"></a>

## [`pandas.Categorical._from_sequence_of_strings`](../../objects/pandas/Categorical.md#categorical-from-sequence-of-strings)

- [ ] <a id="categorical-from-sequence-of-strings-copy-false"></a>`pandas.Categorical._from_sequence_of_strings(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="categorical-from-sequence-of-strings-copy-true"></a>`pandas.Categorical._from_sequence_of_strings(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-categorical-hash-pandas-object"></a>

## [`pandas.Categorical._hash_pandas_object`](../../objects/pandas/Categorical.md#categorical-hash-pandas-object)

- [ ] <a id="categorical-hash-pandas-object-categorize-false"></a>`pandas.Categorical._hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="categorical-hash-pandas-object-categorize-true"></a>`pandas.Categorical._hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-categorical-pad-or-backfill"></a>

## [`pandas.Categorical._pad_or_backfill`](../../objects/pandas/Categorical.md#categorical-pad-or-backfill)

- [ ] <a id="categorical-pad-or-backfill-copy-false"></a>`pandas.Categorical._pad_or_backfill(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="categorical-pad-or-backfill-copy-true"></a>`pandas.Categorical._pad_or_backfill(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="categorical-pad-or-backfill-limit-area-inside"></a>`pandas.Categorical._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="categorical-pad-or-backfill-limit-area-outside"></a>`pandas.Categorical._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="categorical-pad-or-backfill-limit-area-none"></a>`pandas.Categorical._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="categorical-pad-or-backfill-method-backfill"></a>`pandas.Categorical._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="categorical-pad-or-backfill-method-bfill"></a>`pandas.Categorical._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="categorical-pad-or-backfill-method-ffill"></a>`pandas.Categorical._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="categorical-pad-or-backfill-method-pad"></a>`pandas.Categorical._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-categorical-reduce"></a>

## [`pandas.Categorical._reduce`](../../objects/pandas/Categorical.md#categorical-reduce-2)

- [ ] <a id="categorical-reduce-keepdims-false"></a>`pandas.Categorical._reduce(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="categorical-reduce-keepdims-true"></a>`pandas.Categorical._reduce(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="categorical-reduce-skipna-false"></a>`pandas.Categorical._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="categorical-reduce-skipna-true"></a>`pandas.Categorical._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-categorical-argmax"></a>

## [`pandas.Categorical.argmax`](../../objects/pandas/Categorical.md#categorical-argmax)

- [ ] <a id="categorical-argmax-skipna-false"></a>`pandas.Categorical.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="categorical-argmax-skipna-true"></a>`pandas.Categorical.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-categorical-argmin"></a>

## [`pandas.Categorical.argmin`](../../objects/pandas/Categorical.md#categorical-argmin)

- [ ] <a id="categorical-argmin-skipna-false"></a>`pandas.Categorical.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="categorical-argmin-skipna-true"></a>`pandas.Categorical.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-categorical-argsort"></a>

## [`pandas.Categorical.argsort`](../../objects/pandas/Categorical.md#categorical-argsort)

- [ ] <a id="categorical-argsort-ascending-false"></a>`pandas.Categorical.argsort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="categorical-argsort-ascending-true"></a>`pandas.Categorical.argsort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="categorical-argsort-kind-heapsort"></a>`pandas.Categorical.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="categorical-argsort-kind-mergesort"></a>`pandas.Categorical.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="categorical-argsort-kind-quicksort"></a>`pandas.Categorical.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="categorical-argsort-kind-stable"></a>`pandas.Categorical.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation

<a id="section-pandas-categorical-astype"></a>

## [`pandas.Categorical.astype`](../../objects/pandas/Categorical.md#categorical-astype)

- [ ] <a id="categorical-astype-copy-false"></a>`pandas.Categorical.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, declaration
- [ ] <a id="categorical-astype-copy-true"></a>`pandas.Categorical.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, declaration

<a id="section-pandas-categorical-duplicated"></a>

## [`pandas.Categorical.duplicated`](../../objects/pandas/Categorical.md#categorical-duplicated)

- [ ] <a id="categorical-duplicated-keep-first"></a>`pandas.Categorical.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="categorical-duplicated-keep-last"></a>`pandas.Categorical.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="categorical-duplicated-keep-false"></a>`pandas.Categorical.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-categorical-factorize"></a>

## [`pandas.Categorical.factorize`](../../objects/pandas/Categorical.md#categorical-factorize)

- [ ] <a id="categorical-factorize-use-na-sentinel-false"></a>`pandas.Categorical.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="categorical-factorize-use-na-sentinel-true"></a>`pandas.Categorical.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-categorical-fillna"></a>

## [`pandas.Categorical.fillna`](../../objects/pandas/Categorical.md#categorical-fillna)

- [ ] <a id="categorical-fillna-copy-false"></a>`pandas.Categorical.fillna(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="categorical-fillna-copy-true"></a>`pandas.Categorical.fillna(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-categorical-interpolate"></a>

## [`pandas.Categorical.interpolate`](../../objects/pandas/Categorical.md#categorical-interpolate)

- [ ] <a id="categorical-interpolate-copy-false"></a>`pandas.Categorical.interpolate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="categorical-interpolate-copy-true"></a>`pandas.Categorical.interpolate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="categorical-interpolate-limit-area-inside"></a>`pandas.Categorical.interpolate(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="categorical-interpolate-limit-area-outside"></a>`pandas.Categorical.interpolate(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="categorical-interpolate-limit-direction-backward"></a>`pandas.Categorical.interpolate(limit_direction='backward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="categorical-interpolate-limit-direction-both"></a>`pandas.Categorical.interpolate(limit_direction='both')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="categorical-interpolate-limit-direction-forward"></a>`pandas.Categorical.interpolate(limit_direction='forward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="categorical-interpolate-method-akima"></a>`pandas.Categorical.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-barycentric"></a>`pandas.Categorical.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-cubic"></a>`pandas.Categorical.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-cubicspline"></a>`pandas.Categorical.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-from-derivatives"></a>`pandas.Categorical.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-index"></a>`pandas.Categorical.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-krogh"></a>`pandas.Categorical.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-linear"></a>`pandas.Categorical.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-nearest"></a>`pandas.Categorical.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-pchip"></a>`pandas.Categorical.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-piecewise-polynomial"></a>`pandas.Categorical.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-polynomial"></a>`pandas.Categorical.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-quadratic"></a>`pandas.Categorical.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-slinear"></a>`pandas.Categorical.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-spline"></a>`pandas.Categorical.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-time"></a>`pandas.Categorical.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-values"></a>`pandas.Categorical.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="categorical-interpolate-method-zero"></a>`pandas.Categorical.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-categorical-max"></a>

## [`pandas.Categorical.max`](../../objects/pandas/Categorical.md#categorical-max)

- [ ] <a id="categorical-max-skipna-false"></a>`pandas.Categorical.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="categorical-max-skipna-true"></a>`pandas.Categorical.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-categorical-memory-usage"></a>

## [`pandas.Categorical.memory_usage`](../../objects/pandas/Categorical.md#categorical-memory-usage)

- [ ] <a id="categorical-memory-usage-deep-false"></a>`pandas.Categorical.memory_usage(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="categorical-memory-usage-deep-true"></a>`pandas.Categorical.memory_usage(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-categorical-min"></a>

## [`pandas.Categorical.min`](../../objects/pandas/Categorical.md#categorical-min)

- [ ] <a id="categorical-min-skipna-false"></a>`pandas.Categorical.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="categorical-min-skipna-true"></a>`pandas.Categorical.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-categorical-searchsorted"></a>

## [`pandas.Categorical.searchsorted`](../../objects/pandas/Categorical.md#categorical-searchsorted)

- [ ] <a id="categorical-searchsorted-side-left"></a>`pandas.Categorical.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="categorical-searchsorted-side-right"></a>`pandas.Categorical.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-categorical-set-ordered"></a>

## [`pandas.Categorical.set_ordered`](../../objects/pandas/Categorical.md#categorical-set-ordered)

- [ ] <a id="categorical-set-ordered-value-false"></a>`pandas.Categorical.set_ordered(value=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="categorical-set-ordered-value-true"></a>`pandas.Categorical.set_ordered(value=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-categorical-sort"></a>

## [`pandas.Categorical.sort`](../../objects/pandas/Categorical.md#categorical-sort)

- [ ] <a id="categorical-sort-ascending-false"></a>`pandas.Categorical.sort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="categorical-sort-ascending-true"></a>`pandas.Categorical.sort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="categorical-sort-kind-heapsort"></a>`pandas.Categorical.sort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="categorical-sort-kind-mergesort"></a>`pandas.Categorical.sort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="categorical-sort-kind-quicksort"></a>`pandas.Categorical.sort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="categorical-sort-kind-stable"></a>`pandas.Categorical.sort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="categorical-sort-na-position-first"></a>`pandas.Categorical.sort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="categorical-sort-na-position-last"></a>`pandas.Categorical.sort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-categorical-sort-values"></a>

## [`pandas.Categorical.sort_values`](../../objects/pandas/Categorical.md#categorical-sort-values)

- [ ] <a id="categorical-sort-values-ascending-false"></a>`pandas.Categorical.sort_values(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="categorical-sort-values-ascending-true"></a>`pandas.Categorical.sort_values(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="categorical-sort-values-inplace-false"></a>`pandas.Categorical.sort_values(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="categorical-sort-values-inplace-true"></a>`pandas.Categorical.sort_values(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="categorical-sort-values-na-position-first"></a>`pandas.Categorical.sort_values(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="categorical-sort-values-na-position-last"></a>`pandas.Categorical.sort_values(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-categorical-take"></a>

## [`pandas.Categorical.take`](../../objects/pandas/Categorical.md#categorical-take)

- [ ] <a id="categorical-take-allow-fill-false"></a>`pandas.Categorical.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="categorical-take-allow-fill-true"></a>`pandas.Categorical.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default

<a id="section-pandas-categorical-to-numpy"></a>

## [`pandas.Categorical.to_numpy`](../../objects/pandas/Categorical.md#categorical-to-numpy)

- [ ] <a id="categorical-to-numpy-copy-false"></a>`pandas.Categorical.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="categorical-to-numpy-copy-true"></a>`pandas.Categorical.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-categorical-value-counts"></a>

## [`pandas.Categorical.value_counts`](../../objects/pandas/Categorical.md#categorical-value-counts)

- [ ] <a id="categorical-value-counts-dropna-false"></a>`pandas.Categorical.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="categorical-value-counts-dropna-true"></a>`pandas.Categorical.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-categoricaldtype-validate-categories"></a>

## [`pandas.CategoricalDtype.validate_categories`](../../objects/pandas/CategoricalDtype.md#categoricaldtype-validate-categories)

- [ ] <a id="categoricaldtype-validate-categories-fastpath-false"></a>`pandas.CategoricalDtype.validate_categories(fastpath=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="categoricaldtype-validate-categories-fastpath-true"></a>`pandas.CategoricalDtype.validate_categories(fastpath=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-categoricaldtype-validate-ordered"></a>

## [`pandas.CategoricalDtype.validate_ordered`](../../objects/pandas/CategoricalDtype.md#categoricaldtype-validate-ordered)

- [ ] <a id="categoricaldtype-validate-ordered-ordered-false"></a>`pandas.CategoricalDtype.validate_ordered(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="categoricaldtype-validate-ordered-ordered-true"></a>`pandas.CategoricalDtype.validate_ordered(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-arrowextensionarray-array"></a>

## [`pandas.arrays.ArrowExtensionArray.__array__`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-array)

- [ ] <a id="arrays-arrowextensionarray-array-copy-false"></a>`pandas.arrays.ArrowExtensionArray.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-arrowextensionarray-array-copy-none"></a>`pandas.arrays.ArrowExtensionArray.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-arrowextensionarray-array-copy-true"></a>`pandas.arrays.ArrowExtensionArray.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-arrays-arrowextensionarray-accumulate"></a>

## [`pandas.arrays.ArrowExtensionArray._accumulate`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-accumulate)

- [ ] <a id="arrays-arrowextensionarray-accumulate-skipna-false"></a>`pandas.arrays.ArrowExtensionArray._accumulate(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-accumulate-skipna-true"></a>`pandas.arrays.ArrowExtensionArray._accumulate(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-formatter"></a>

## [`pandas.arrays.ArrowExtensionArray._formatter`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-formatter)

- [ ] <a id="arrays-arrowextensionarray-formatter-boxed-false"></a>`pandas.arrays.ArrowExtensionArray._formatter(boxed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-formatter-boxed-true"></a>`pandas.arrays.ArrowExtensionArray._formatter(boxed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-from-sequence"></a>

## [`pandas.arrays.ArrowExtensionArray._from_sequence`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-from-sequence)

- [ ] <a id="arrays-arrowextensionarray-from-sequence-copy-false"></a>`pandas.arrays.ArrowExtensionArray._from_sequence(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-from-sequence-copy-true"></a>`pandas.arrays.ArrowExtensionArray._from_sequence(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-from-sequence-of-strings"></a>

## [`pandas.arrays.ArrowExtensionArray._from_sequence_of_strings`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-from-sequence-of-strings)

- [ ] <a id="arrays-arrowextensionarray-from-sequence-of-strings-copy-false"></a>`pandas.arrays.ArrowExtensionArray._from_sequence_of_strings(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-from-sequence-of-strings-copy-true"></a>`pandas.arrays.ArrowExtensionArray._from_sequence_of_strings(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-hash-pandas-object"></a>

## [`pandas.arrays.ArrowExtensionArray._hash_pandas_object`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-hash-pandas-object)

- [ ] <a id="arrays-arrowextensionarray-hash-pandas-object-categorize-false"></a>`pandas.arrays.ArrowExtensionArray._hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-arrowextensionarray-hash-pandas-object-categorize-true"></a>`pandas.arrays.ArrowExtensionArray._hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-arrowextensionarray-pad-or-backfill"></a>

## [`pandas.arrays.ArrowExtensionArray._pad_or_backfill`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-pad-or-backfill)

- [ ] <a id="arrays-arrowextensionarray-pad-or-backfill-copy-false"></a>`pandas.arrays.ArrowExtensionArray._pad_or_backfill(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-pad-or-backfill-copy-true"></a>`pandas.arrays.ArrowExtensionArray._pad_or_backfill(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-pad-or-backfill-limit-area-inside"></a>`pandas.arrays.ArrowExtensionArray._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-arrowextensionarray-pad-or-backfill-limit-area-outside"></a>`pandas.arrays.ArrowExtensionArray._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-arrowextensionarray-pad-or-backfill-limit-area-none"></a>`pandas.arrays.ArrowExtensionArray._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-arrowextensionarray-pad-or-backfill-method-backfill"></a>`pandas.arrays.ArrowExtensionArray._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-arrowextensionarray-pad-or-backfill-method-bfill"></a>`pandas.arrays.ArrowExtensionArray._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-arrowextensionarray-pad-or-backfill-method-ffill"></a>`pandas.arrays.ArrowExtensionArray._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-arrowextensionarray-pad-or-backfill-method-pad"></a>`pandas.arrays.ArrowExtensionArray._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-arrays-arrowextensionarray-reduce"></a>

## [`pandas.arrays.ArrowExtensionArray._reduce`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-reduce)

- [ ] <a id="arrays-arrowextensionarray-reduce-keepdims-false"></a>`pandas.arrays.ArrowExtensionArray._reduce(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-reduce-keepdims-true"></a>`pandas.arrays.ArrowExtensionArray._reduce(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-reduce-skipna-false"></a>`pandas.arrays.ArrowExtensionArray._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-reduce-skipna-true"></a>`pandas.arrays.ArrowExtensionArray._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-all"></a>

## [`pandas.arrays.ArrowExtensionArray.all`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-all)

- [ ] <a id="arrays-arrowextensionarray-all-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.all(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration
- [ ] <a id="arrays-arrowextensionarray-all-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.all(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration

<a id="section-pandas-arrays-arrowextensionarray-any"></a>

## [`pandas.arrays.ArrowExtensionArray.any`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-any)

- [ ] <a id="arrays-arrowextensionarray-any-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.any(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration
- [ ] <a id="arrays-arrowextensionarray-any-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.any(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration

<a id="section-pandas-arrays-arrowextensionarray-argmax"></a>

## [`pandas.arrays.ArrowExtensionArray.argmax`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-argmax)

- [ ] <a id="arrays-arrowextensionarray-argmax-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-argmax-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-argmin"></a>

## [`pandas.arrays.ArrowExtensionArray.argmin`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-argmin)

- [ ] <a id="arrays-arrowextensionarray-argmin-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-argmin-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-argsort"></a>

## [`pandas.arrays.ArrowExtensionArray.argsort`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-argsort)

- [ ] <a id="arrays-arrowextensionarray-argsort-ascending-false"></a>`pandas.arrays.ArrowExtensionArray.argsort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-argsort-ascending-true"></a>`pandas.arrays.ArrowExtensionArray.argsort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-argsort-kind-heapsort"></a>`pandas.arrays.ArrowExtensionArray.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowextensionarray-argsort-kind-mergesort"></a>`pandas.arrays.ArrowExtensionArray.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowextensionarray-argsort-kind-quicksort"></a>`pandas.arrays.ArrowExtensionArray.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowextensionarray-argsort-kind-stable"></a>`pandas.arrays.ArrowExtensionArray.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowextensionarray-argsort-na-position-first"></a>`pandas.arrays.ArrowExtensionArray.argsort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-arrowextensionarray-argsort-na-position-last"></a>`pandas.arrays.ArrowExtensionArray.argsort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-arrowextensionarray-astype"></a>

## [`pandas.arrays.ArrowExtensionArray.astype`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-astype)

- [ ] <a id="arrays-arrowextensionarray-astype-copy-false"></a>`pandas.arrays.ArrowExtensionArray.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, declaration
- [ ] <a id="arrays-arrowextensionarray-astype-copy-true"></a>`pandas.arrays.ArrowExtensionArray.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, declaration

<a id="section-pandas-arrays-arrowextensionarray-duplicated"></a>

## [`pandas.arrays.ArrowExtensionArray.duplicated`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-duplicated)

- [ ] <a id="arrays-arrowextensionarray-duplicated-keep-first"></a>`pandas.arrays.ArrowExtensionArray.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-arrowextensionarray-duplicated-keep-last"></a>`pandas.arrays.ArrowExtensionArray.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-arrowextensionarray-duplicated-keep-false"></a>`pandas.arrays.ArrowExtensionArray.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-arrays-arrowextensionarray-factorize"></a>

## [`pandas.arrays.ArrowExtensionArray.factorize`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-factorize)

- [ ] <a id="arrays-arrowextensionarray-factorize-use-na-sentinel-false"></a>`pandas.arrays.ArrowExtensionArray.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-factorize-use-na-sentinel-true"></a>`pandas.arrays.ArrowExtensionArray.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-fillna"></a>

## [`pandas.arrays.ArrowExtensionArray.fillna`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-fillna)

- [ ] <a id="arrays-arrowextensionarray-fillna-copy-false"></a>`pandas.arrays.ArrowExtensionArray.fillna(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-fillna-copy-true"></a>`pandas.arrays.ArrowExtensionArray.fillna(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-interpolate"></a>

## [`pandas.arrays.ArrowExtensionArray.interpolate`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-interpolate)

- [ ] <a id="arrays-arrowextensionarray-interpolate-copy-false"></a>`pandas.arrays.ArrowExtensionArray.interpolate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-copy-true"></a>`pandas.arrays.ArrowExtensionArray.interpolate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-akima"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-barycentric"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-cubic"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-cubicspline"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-from-derivatives"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-index"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-krogh"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-linear"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-nearest"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-pchip"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-piecewise-polynomial"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-polynomial"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-quadratic"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-slinear"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-spline"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-time"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-values"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowextensionarray-interpolate-method-zero"></a>`pandas.arrays.ArrowExtensionArray.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-arrays-arrowextensionarray-kurt"></a>

## [`pandas.arrays.ArrowExtensionArray.kurt`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-kurt)

- [ ] <a id="arrays-arrowextensionarray-kurt-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.kurt(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-kurt-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.kurt(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-map"></a>

## [`pandas.arrays.ArrowExtensionArray.map`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-map)

- [ ] <a id="arrays-arrowextensionarray-map-na-action-ignore"></a>`pandas.arrays.ArrowExtensionArray.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="arrays-arrowextensionarray-map-na-action-none"></a>`pandas.arrays.ArrowExtensionArray.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-arrays-arrowextensionarray-max"></a>

## [`pandas.arrays.ArrowExtensionArray.max`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-max)

- [ ] <a id="arrays-arrowextensionarray-max-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-max-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-mean"></a>

## [`pandas.arrays.ArrowExtensionArray.mean`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-mean)

- [ ] <a id="arrays-arrowextensionarray-mean-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-mean-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-median"></a>

## [`pandas.arrays.ArrowExtensionArray.median`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-median)

- [ ] <a id="arrays-arrowextensionarray-median-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-median-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-min"></a>

## [`pandas.arrays.ArrowExtensionArray.min`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-min)

- [ ] <a id="arrays-arrowextensionarray-min-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-min-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-prod"></a>

## [`pandas.arrays.ArrowExtensionArray.prod`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-prod)

- [ ] <a id="arrays-arrowextensionarray-prod-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.prod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-prod-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.prod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-ravel"></a>

## [`pandas.arrays.ArrowExtensionArray.ravel`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-ravel)

- [ ] <a id="arrays-arrowextensionarray-ravel-order-a"></a>`pandas.arrays.ArrowExtensionArray.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-arrowextensionarray-ravel-order-c"></a>`pandas.arrays.ArrowExtensionArray.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-arrowextensionarray-ravel-order-f"></a>`pandas.arrays.ArrowExtensionArray.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-arrowextensionarray-ravel-order-k"></a>`pandas.arrays.ArrowExtensionArray.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-arrowextensionarray-ravel-order-none"></a>`pandas.arrays.ArrowExtensionArray.ravel(order=None)` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring

<a id="section-pandas-arrays-arrowextensionarray-searchsorted"></a>

## [`pandas.arrays.ArrowExtensionArray.searchsorted`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-searchsorted)

- [ ] <a id="arrays-arrowextensionarray-searchsorted-side-left"></a>`pandas.arrays.ArrowExtensionArray.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="arrays-arrowextensionarray-searchsorted-side-right"></a>`pandas.arrays.ArrowExtensionArray.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-arrays-arrowextensionarray-sem"></a>

## [`pandas.arrays.ArrowExtensionArray.sem`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-sem)

- [ ] <a id="arrays-arrowextensionarray-sem-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.sem(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-sem-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.sem(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-skew"></a>

## [`pandas.arrays.ArrowExtensionArray.skew`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-skew)

- [ ] <a id="arrays-arrowextensionarray-skew-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.skew(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-skew-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.skew(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-sort"></a>

## [`pandas.arrays.ArrowExtensionArray.sort`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-sort)

- [ ] <a id="arrays-arrowextensionarray-sort-ascending-false"></a>`pandas.arrays.ArrowExtensionArray.sort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-sort-ascending-true"></a>`pandas.arrays.ArrowExtensionArray.sort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-sort-kind-heapsort"></a>`pandas.arrays.ArrowExtensionArray.sort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowextensionarray-sort-kind-mergesort"></a>`pandas.arrays.ArrowExtensionArray.sort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowextensionarray-sort-kind-quicksort"></a>`pandas.arrays.ArrowExtensionArray.sort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowextensionarray-sort-kind-stable"></a>`pandas.arrays.ArrowExtensionArray.sort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowextensionarray-sort-na-position-first"></a>`pandas.arrays.ArrowExtensionArray.sort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-arrowextensionarray-sort-na-position-last"></a>`pandas.arrays.ArrowExtensionArray.sort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-arrowextensionarray-std"></a>

## [`pandas.arrays.ArrowExtensionArray.std`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-std)

- [ ] <a id="arrays-arrowextensionarray-std-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-std-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-sum"></a>

## [`pandas.arrays.ArrowExtensionArray.sum`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-sum)

- [ ] <a id="arrays-arrowextensionarray-sum-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.sum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-sum-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.sum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-take"></a>

## [`pandas.arrays.ArrowExtensionArray.take`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-take)

- [ ] <a id="arrays-arrowextensionarray-take-allow-fill-false"></a>`pandas.arrays.ArrowExtensionArray.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-take-allow-fill-true"></a>`pandas.arrays.ArrowExtensionArray.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-to-numpy"></a>

## [`pandas.arrays.ArrowExtensionArray.to_numpy`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-to-numpy)

- [ ] <a id="arrays-arrowextensionarray-to-numpy-copy-false"></a>`pandas.arrays.ArrowExtensionArray.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-to-numpy-copy-true"></a>`pandas.arrays.ArrowExtensionArray.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-value-counts"></a>

## [`pandas.arrays.ArrowExtensionArray.value_counts`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-value-counts)

- [ ] <a id="arrays-arrowextensionarray-value-counts-dropna-false"></a>`pandas.arrays.ArrowExtensionArray.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-value-counts-dropna-true"></a>`pandas.arrays.ArrowExtensionArray.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-arrays-arrowextensionarray-var"></a>

## [`pandas.arrays.ArrowExtensionArray.var`](../../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-var)

- [ ] <a id="arrays-arrowextensionarray-var-skipna-false"></a>`pandas.arrays.ArrowExtensionArray.var(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowextensionarray-var-skipna-true"></a>`pandas.arrays.ArrowExtensionArray.var(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-array"></a>

## [`pandas.arrays.ArrowStringArray.__array__`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-array)

- [ ] <a id="arrays-arrowstringarray-array-copy-false"></a>`pandas.arrays.ArrowStringArray.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-arrowstringarray-array-copy-none"></a>`pandas.arrays.ArrowStringArray.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-arrowstringarray-array-copy-true"></a>`pandas.arrays.ArrowStringArray.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-arrays-arrowstringarray-accumulate"></a>

## [`pandas.arrays.ArrowStringArray._accumulate`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-accumulate)

- [ ] <a id="arrays-arrowstringarray-accumulate-skipna-false"></a>`pandas.arrays.ArrowStringArray._accumulate(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-accumulate-skipna-true"></a>`pandas.arrays.ArrowStringArray._accumulate(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-formatter"></a>

## [`pandas.arrays.ArrowStringArray._formatter`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-formatter)

- [ ] <a id="arrays-arrowstringarray-formatter-boxed-false"></a>`pandas.arrays.ArrowStringArray._formatter(boxed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-formatter-boxed-true"></a>`pandas.arrays.ArrowStringArray._formatter(boxed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-from-sequence"></a>

## [`pandas.arrays.ArrowStringArray._from_sequence`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-from-sequence)

- [ ] <a id="arrays-arrowstringarray-from-sequence-copy-false"></a>`pandas.arrays.ArrowStringArray._from_sequence(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-from-sequence-copy-true"></a>`pandas.arrays.ArrowStringArray._from_sequence(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-from-sequence-of-strings"></a>

## [`pandas.arrays.ArrowStringArray._from_sequence_of_strings`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-from-sequence-of-strings)

- [ ] <a id="arrays-arrowstringarray-from-sequence-of-strings-copy-false"></a>`pandas.arrays.ArrowStringArray._from_sequence_of_strings(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-from-sequence-of-strings-copy-true"></a>`pandas.arrays.ArrowStringArray._from_sequence_of_strings(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-hash-pandas-object"></a>

## [`pandas.arrays.ArrowStringArray._hash_pandas_object`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-hash-pandas-object)

- [ ] <a id="arrays-arrowstringarray-hash-pandas-object-categorize-false"></a>`pandas.arrays.ArrowStringArray._hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-arrowstringarray-hash-pandas-object-categorize-true"></a>`pandas.arrays.ArrowStringArray._hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-arrowstringarray-pad-or-backfill"></a>

## [`pandas.arrays.ArrowStringArray._pad_or_backfill`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-pad-or-backfill)

- [ ] <a id="arrays-arrowstringarray-pad-or-backfill-copy-false"></a>`pandas.arrays.ArrowStringArray._pad_or_backfill(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-pad-or-backfill-copy-true"></a>`pandas.arrays.ArrowStringArray._pad_or_backfill(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-pad-or-backfill-limit-area-inside"></a>`pandas.arrays.ArrowStringArray._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-arrowstringarray-pad-or-backfill-limit-area-outside"></a>`pandas.arrays.ArrowStringArray._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-arrowstringarray-pad-or-backfill-limit-area-none"></a>`pandas.arrays.ArrowStringArray._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-arrowstringarray-pad-or-backfill-method-backfill"></a>`pandas.arrays.ArrowStringArray._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-arrowstringarray-pad-or-backfill-method-bfill"></a>`pandas.arrays.ArrowStringArray._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-arrowstringarray-pad-or-backfill-method-ffill"></a>`pandas.arrays.ArrowStringArray._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-arrowstringarray-pad-or-backfill-method-pad"></a>`pandas.arrays.ArrowStringArray._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-arrays-arrowstringarray-reduce"></a>

## [`pandas.arrays.ArrowStringArray._reduce`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-reduce)

- [ ] <a id="arrays-arrowstringarray-reduce-keepdims-false"></a>`pandas.arrays.ArrowStringArray._reduce(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-reduce-keepdims-true"></a>`pandas.arrays.ArrowStringArray._reduce(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-reduce-skipna-false"></a>`pandas.arrays.ArrowStringArray._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-reduce-skipna-true"></a>`pandas.arrays.ArrowStringArray._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-all"></a>

## [`pandas.arrays.ArrowStringArray.all`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-all)

- [ ] <a id="arrays-arrowstringarray-all-skipna-false"></a>`pandas.arrays.ArrowStringArray.all(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration
- [ ] <a id="arrays-arrowstringarray-all-skipna-true"></a>`pandas.arrays.ArrowStringArray.all(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration

<a id="section-pandas-arrays-arrowstringarray-any"></a>

## [`pandas.arrays.ArrowStringArray.any`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-any)

- [ ] <a id="arrays-arrowstringarray-any-skipna-false"></a>`pandas.arrays.ArrowStringArray.any(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration
- [ ] <a id="arrays-arrowstringarray-any-skipna-true"></a>`pandas.arrays.ArrowStringArray.any(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration

<a id="section-pandas-arrays-arrowstringarray-argmax"></a>

## [`pandas.arrays.ArrowStringArray.argmax`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-argmax)

- [ ] <a id="arrays-arrowstringarray-argmax-skipna-false"></a>`pandas.arrays.ArrowStringArray.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-argmax-skipna-true"></a>`pandas.arrays.ArrowStringArray.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-argmin"></a>

## [`pandas.arrays.ArrowStringArray.argmin`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-argmin)

- [ ] <a id="arrays-arrowstringarray-argmin-skipna-false"></a>`pandas.arrays.ArrowStringArray.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-argmin-skipna-true"></a>`pandas.arrays.ArrowStringArray.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-argsort"></a>

## [`pandas.arrays.ArrowStringArray.argsort`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-argsort)

- [ ] <a id="arrays-arrowstringarray-argsort-ascending-false"></a>`pandas.arrays.ArrowStringArray.argsort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-argsort-ascending-true"></a>`pandas.arrays.ArrowStringArray.argsort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-argsort-kind-heapsort"></a>`pandas.arrays.ArrowStringArray.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowstringarray-argsort-kind-mergesort"></a>`pandas.arrays.ArrowStringArray.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowstringarray-argsort-kind-quicksort"></a>`pandas.arrays.ArrowStringArray.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowstringarray-argsort-kind-stable"></a>`pandas.arrays.ArrowStringArray.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowstringarray-argsort-na-position-first"></a>`pandas.arrays.ArrowStringArray.argsort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-arrowstringarray-argsort-na-position-last"></a>`pandas.arrays.ArrowStringArray.argsort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-arrowstringarray-astype"></a>

## [`pandas.arrays.ArrowStringArray.astype`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-astype)

- [ ] <a id="arrays-arrowstringarray-astype-copy-false"></a>`pandas.arrays.ArrowStringArray.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-astype-copy-true"></a>`pandas.arrays.ArrowStringArray.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-duplicated"></a>

## [`pandas.arrays.ArrowStringArray.duplicated`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-duplicated)

- [ ] <a id="arrays-arrowstringarray-duplicated-keep-first"></a>`pandas.arrays.ArrowStringArray.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-arrowstringarray-duplicated-keep-last"></a>`pandas.arrays.ArrowStringArray.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-arrowstringarray-duplicated-keep-false"></a>`pandas.arrays.ArrowStringArray.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-arrays-arrowstringarray-factorize"></a>

## [`pandas.arrays.ArrowStringArray.factorize`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-factorize)

- [ ] <a id="arrays-arrowstringarray-factorize-use-na-sentinel-false"></a>`pandas.arrays.ArrowStringArray.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-factorize-use-na-sentinel-true"></a>`pandas.arrays.ArrowStringArray.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-fillna"></a>

## [`pandas.arrays.ArrowStringArray.fillna`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-fillna)

- [ ] <a id="arrays-arrowstringarray-fillna-copy-false"></a>`pandas.arrays.ArrowStringArray.fillna(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-fillna-copy-true"></a>`pandas.arrays.ArrowStringArray.fillna(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-interpolate"></a>

## [`pandas.arrays.ArrowStringArray.interpolate`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-interpolate)

- [ ] <a id="arrays-arrowstringarray-interpolate-copy-false"></a>`pandas.arrays.ArrowStringArray.interpolate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-copy-true"></a>`pandas.arrays.ArrowStringArray.interpolate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-akima"></a>`pandas.arrays.ArrowStringArray.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-barycentric"></a>`pandas.arrays.ArrowStringArray.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-cubic"></a>`pandas.arrays.ArrowStringArray.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-cubicspline"></a>`pandas.arrays.ArrowStringArray.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-from-derivatives"></a>`pandas.arrays.ArrowStringArray.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-index"></a>`pandas.arrays.ArrowStringArray.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-krogh"></a>`pandas.arrays.ArrowStringArray.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-linear"></a>`pandas.arrays.ArrowStringArray.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-nearest"></a>`pandas.arrays.ArrowStringArray.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-pchip"></a>`pandas.arrays.ArrowStringArray.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-piecewise-polynomial"></a>`pandas.arrays.ArrowStringArray.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-polynomial"></a>`pandas.arrays.ArrowStringArray.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-quadratic"></a>`pandas.arrays.ArrowStringArray.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-slinear"></a>`pandas.arrays.ArrowStringArray.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-spline"></a>`pandas.arrays.ArrowStringArray.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-time"></a>`pandas.arrays.ArrowStringArray.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-values"></a>`pandas.arrays.ArrowStringArray.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-arrowstringarray-interpolate-method-zero"></a>`pandas.arrays.ArrowStringArray.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-arrays-arrowstringarray-kurt"></a>

## [`pandas.arrays.ArrowStringArray.kurt`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-kurt)

- [ ] <a id="arrays-arrowstringarray-kurt-skipna-false"></a>`pandas.arrays.ArrowStringArray.kurt(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-kurt-skipna-true"></a>`pandas.arrays.ArrowStringArray.kurt(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-map"></a>

## [`pandas.arrays.ArrowStringArray.map`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-map)

- [ ] <a id="arrays-arrowstringarray-map-na-action-ignore"></a>`pandas.arrays.ArrowStringArray.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="arrays-arrowstringarray-map-na-action-none"></a>`pandas.arrays.ArrowStringArray.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-arrays-arrowstringarray-max"></a>

## [`pandas.arrays.ArrowStringArray.max`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-max)

- [ ] <a id="arrays-arrowstringarray-max-skipna-false"></a>`pandas.arrays.ArrowStringArray.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-max-skipna-true"></a>`pandas.arrays.ArrowStringArray.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-mean"></a>

## [`pandas.arrays.ArrowStringArray.mean`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-mean)

- [ ] <a id="arrays-arrowstringarray-mean-skipna-false"></a>`pandas.arrays.ArrowStringArray.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-mean-skipna-true"></a>`pandas.arrays.ArrowStringArray.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-median"></a>

## [`pandas.arrays.ArrowStringArray.median`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-median)

- [ ] <a id="arrays-arrowstringarray-median-skipna-false"></a>`pandas.arrays.ArrowStringArray.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-median-skipna-true"></a>`pandas.arrays.ArrowStringArray.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-min"></a>

## [`pandas.arrays.ArrowStringArray.min`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-min)

- [ ] <a id="arrays-arrowstringarray-min-skipna-false"></a>`pandas.arrays.ArrowStringArray.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-min-skipna-true"></a>`pandas.arrays.ArrowStringArray.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-prod"></a>

## [`pandas.arrays.ArrowStringArray.prod`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-prod)

- [ ] <a id="arrays-arrowstringarray-prod-skipna-false"></a>`pandas.arrays.ArrowStringArray.prod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-prod-skipna-true"></a>`pandas.arrays.ArrowStringArray.prod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-ravel"></a>

## [`pandas.arrays.ArrowStringArray.ravel`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-ravel)

- [ ] <a id="arrays-arrowstringarray-ravel-order-a"></a>`pandas.arrays.ArrowStringArray.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-arrowstringarray-ravel-order-c"></a>`pandas.arrays.ArrowStringArray.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-arrowstringarray-ravel-order-f"></a>`pandas.arrays.ArrowStringArray.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-arrowstringarray-ravel-order-k"></a>`pandas.arrays.ArrowStringArray.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-arrowstringarray-ravel-order-none"></a>`pandas.arrays.ArrowStringArray.ravel(order=None)` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring

<a id="section-pandas-arrays-arrowstringarray-searchsorted"></a>

## [`pandas.arrays.ArrowStringArray.searchsorted`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-searchsorted)

- [ ] <a id="arrays-arrowstringarray-searchsorted-side-left"></a>`pandas.arrays.ArrowStringArray.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="arrays-arrowstringarray-searchsorted-side-right"></a>`pandas.arrays.ArrowStringArray.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-arrays-arrowstringarray-sem"></a>

## [`pandas.arrays.ArrowStringArray.sem`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-sem)

- [ ] <a id="arrays-arrowstringarray-sem-skipna-false"></a>`pandas.arrays.ArrowStringArray.sem(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-sem-skipna-true"></a>`pandas.arrays.ArrowStringArray.sem(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-skew"></a>

## [`pandas.arrays.ArrowStringArray.skew`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-skew)

- [ ] <a id="arrays-arrowstringarray-skew-skipna-false"></a>`pandas.arrays.ArrowStringArray.skew(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-skew-skipna-true"></a>`pandas.arrays.ArrowStringArray.skew(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-sort"></a>

## [`pandas.arrays.ArrowStringArray.sort`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-sort)

- [ ] <a id="arrays-arrowstringarray-sort-ascending-false"></a>`pandas.arrays.ArrowStringArray.sort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-sort-ascending-true"></a>`pandas.arrays.ArrowStringArray.sort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-sort-kind-heapsort"></a>`pandas.arrays.ArrowStringArray.sort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowstringarray-sort-kind-mergesort"></a>`pandas.arrays.ArrowStringArray.sort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowstringarray-sort-kind-quicksort"></a>`pandas.arrays.ArrowStringArray.sort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowstringarray-sort-kind-stable"></a>`pandas.arrays.ArrowStringArray.sort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-arrowstringarray-sort-na-position-first"></a>`pandas.arrays.ArrowStringArray.sort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-arrowstringarray-sort-na-position-last"></a>`pandas.arrays.ArrowStringArray.sort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-arrowstringarray-std"></a>

## [`pandas.arrays.ArrowStringArray.std`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-std)

- [ ] <a id="arrays-arrowstringarray-std-skipna-false"></a>`pandas.arrays.ArrowStringArray.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-std-skipna-true"></a>`pandas.arrays.ArrowStringArray.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-sum"></a>

## [`pandas.arrays.ArrowStringArray.sum`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-sum)

- [ ] <a id="arrays-arrowstringarray-sum-skipna-false"></a>`pandas.arrays.ArrowStringArray.sum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-sum-skipna-true"></a>`pandas.arrays.ArrowStringArray.sum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-take"></a>

## [`pandas.arrays.ArrowStringArray.take`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-take)

- [ ] <a id="arrays-arrowstringarray-take-allow-fill-false"></a>`pandas.arrays.ArrowStringArray.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-take-allow-fill-true"></a>`pandas.arrays.ArrowStringArray.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-to-numpy"></a>

## [`pandas.arrays.ArrowStringArray.to_numpy`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-to-numpy)

- [ ] <a id="arrays-arrowstringarray-to-numpy-copy-false"></a>`pandas.arrays.ArrowStringArray.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-to-numpy-copy-true"></a>`pandas.arrays.ArrowStringArray.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-value-counts"></a>

## [`pandas.arrays.ArrowStringArray.value_counts`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-value-counts)

- [ ] <a id="arrays-arrowstringarray-value-counts-dropna-false"></a>`pandas.arrays.ArrowStringArray.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-value-counts-dropna-true"></a>`pandas.arrays.ArrowStringArray.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-arrays-arrowstringarray-var"></a>

## [`pandas.arrays.ArrowStringArray.var`](../../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-var)

- [ ] <a id="arrays-arrowstringarray-var-skipna-false"></a>`pandas.arrays.ArrowStringArray.var(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-arrowstringarray-var-skipna-true"></a>`pandas.arrays.ArrowStringArray.var(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-array"></a>

## [`pandas.arrays.BooleanArray.__array__`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-array)

- [ ] <a id="arrays-booleanarray-array-copy-false"></a>`pandas.arrays.BooleanArray.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-booleanarray-array-copy-none"></a>`pandas.arrays.BooleanArray.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-booleanarray-array-copy-true"></a>`pandas.arrays.BooleanArray.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-arrays-booleanarray-accumulate"></a>

## [`pandas.arrays.BooleanArray._accumulate`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-accumulate)

- [ ] <a id="arrays-booleanarray-accumulate-skipna-false"></a>`pandas.arrays.BooleanArray._accumulate(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-accumulate-skipna-true"></a>`pandas.arrays.BooleanArray._accumulate(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-formatter"></a>

## [`pandas.arrays.BooleanArray._formatter`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-formatter)

- [ ] <a id="arrays-booleanarray-formatter-boxed-false"></a>`pandas.arrays.BooleanArray._formatter(boxed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-booleanarray-formatter-boxed-true"></a>`pandas.arrays.BooleanArray._formatter(boxed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-from-sequence"></a>

## [`pandas.arrays.BooleanArray._from_sequence`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-from-sequence)

- [ ] <a id="arrays-booleanarray-from-sequence-copy-false"></a>`pandas.arrays.BooleanArray._from_sequence(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-booleanarray-from-sequence-copy-true"></a>`pandas.arrays.BooleanArray._from_sequence(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-from-sequence-of-strings"></a>

## [`pandas.arrays.BooleanArray._from_sequence_of_strings`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-from-sequence-of-strings)

- [ ] <a id="arrays-booleanarray-from-sequence-of-strings-copy-false"></a>`pandas.arrays.BooleanArray._from_sequence_of_strings(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-booleanarray-from-sequence-of-strings-copy-true"></a>`pandas.arrays.BooleanArray._from_sequence_of_strings(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-hash-pandas-object"></a>

## [`pandas.arrays.BooleanArray._hash_pandas_object`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-hash-pandas-object)

- [ ] <a id="arrays-booleanarray-hash-pandas-object-categorize-false"></a>`pandas.arrays.BooleanArray._hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-booleanarray-hash-pandas-object-categorize-true"></a>`pandas.arrays.BooleanArray._hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-booleanarray-pad-or-backfill"></a>

## [`pandas.arrays.BooleanArray._pad_or_backfill`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-pad-or-backfill)

- [ ] <a id="arrays-booleanarray-pad-or-backfill-copy-false"></a>`pandas.arrays.BooleanArray._pad_or_backfill(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-booleanarray-pad-or-backfill-copy-true"></a>`pandas.arrays.BooleanArray._pad_or_backfill(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-booleanarray-pad-or-backfill-limit-area-inside"></a>`pandas.arrays.BooleanArray._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-booleanarray-pad-or-backfill-limit-area-outside"></a>`pandas.arrays.BooleanArray._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-booleanarray-pad-or-backfill-limit-area-none"></a>`pandas.arrays.BooleanArray._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-booleanarray-pad-or-backfill-method-backfill"></a>`pandas.arrays.BooleanArray._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-booleanarray-pad-or-backfill-method-bfill"></a>`pandas.arrays.BooleanArray._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-booleanarray-pad-or-backfill-method-ffill"></a>`pandas.arrays.BooleanArray._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-booleanarray-pad-or-backfill-method-pad"></a>`pandas.arrays.BooleanArray._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-arrays-booleanarray-reduce"></a>

## [`pandas.arrays.BooleanArray._reduce`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-reduce)

- [ ] <a id="arrays-booleanarray-reduce-keepdims-false"></a>`pandas.arrays.BooleanArray._reduce(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-booleanarray-reduce-keepdims-true"></a>`pandas.arrays.BooleanArray._reduce(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-booleanarray-reduce-skipna-false"></a>`pandas.arrays.BooleanArray._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-reduce-skipna-true"></a>`pandas.arrays.BooleanArray._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-all"></a>

## [`pandas.arrays.BooleanArray.all`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-all)

- [ ] <a id="arrays-booleanarray-all-skipna-false"></a>`pandas.arrays.BooleanArray.all(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration
- [ ] <a id="arrays-booleanarray-all-skipna-true"></a>`pandas.arrays.BooleanArray.all(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration

<a id="section-pandas-arrays-booleanarray-any"></a>

## [`pandas.arrays.BooleanArray.any`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-any)

- [ ] <a id="arrays-booleanarray-any-skipna-false"></a>`pandas.arrays.BooleanArray.any(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration
- [ ] <a id="arrays-booleanarray-any-skipna-true"></a>`pandas.arrays.BooleanArray.any(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration

<a id="section-pandas-arrays-booleanarray-argmax"></a>

## [`pandas.arrays.BooleanArray.argmax`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-argmax)

- [ ] <a id="arrays-booleanarray-argmax-skipna-false"></a>`pandas.arrays.BooleanArray.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-argmax-skipna-true"></a>`pandas.arrays.BooleanArray.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-argmin"></a>

## [`pandas.arrays.BooleanArray.argmin`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-argmin)

- [ ] <a id="arrays-booleanarray-argmin-skipna-false"></a>`pandas.arrays.BooleanArray.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-argmin-skipna-true"></a>`pandas.arrays.BooleanArray.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-argsort"></a>

## [`pandas.arrays.BooleanArray.argsort`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-argsort)

- [ ] <a id="arrays-booleanarray-argsort-ascending-false"></a>`pandas.arrays.BooleanArray.argsort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-booleanarray-argsort-ascending-true"></a>`pandas.arrays.BooleanArray.argsort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-booleanarray-argsort-kind-heapsort"></a>`pandas.arrays.BooleanArray.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-booleanarray-argsort-kind-mergesort"></a>`pandas.arrays.BooleanArray.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-booleanarray-argsort-kind-quicksort"></a>`pandas.arrays.BooleanArray.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-booleanarray-argsort-kind-stable"></a>`pandas.arrays.BooleanArray.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-booleanarray-argsort-na-position-first"></a>`pandas.arrays.BooleanArray.argsort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-booleanarray-argsort-na-position-last"></a>`pandas.arrays.BooleanArray.argsort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-booleanarray-astype"></a>

## [`pandas.arrays.BooleanArray.astype`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-astype)

- [ ] <a id="arrays-booleanarray-astype-copy-false"></a>`pandas.arrays.BooleanArray.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, declaration
- [ ] <a id="arrays-booleanarray-astype-copy-true"></a>`pandas.arrays.BooleanArray.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, declaration

<a id="section-pandas-arrays-booleanarray-duplicated"></a>

## [`pandas.arrays.BooleanArray.duplicated`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-duplicated)

- [ ] <a id="arrays-booleanarray-duplicated-keep-first"></a>`pandas.arrays.BooleanArray.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-booleanarray-duplicated-keep-last"></a>`pandas.arrays.BooleanArray.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-booleanarray-duplicated-keep-false"></a>`pandas.arrays.BooleanArray.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-arrays-booleanarray-factorize"></a>

## [`pandas.arrays.BooleanArray.factorize`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-factorize)

- [ ] <a id="arrays-booleanarray-factorize-use-na-sentinel-false"></a>`pandas.arrays.BooleanArray.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="arrays-booleanarray-factorize-use-na-sentinel-true"></a>`pandas.arrays.BooleanArray.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-fillna"></a>

## [`pandas.arrays.BooleanArray.fillna`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-fillna)

- [ ] <a id="arrays-booleanarray-fillna-copy-false"></a>`pandas.arrays.BooleanArray.fillna(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-booleanarray-fillna-copy-true"></a>`pandas.arrays.BooleanArray.fillna(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-interpolate"></a>

## [`pandas.arrays.BooleanArray.interpolate`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-interpolate)

- [ ] <a id="arrays-booleanarray-interpolate-copy-false"></a>`pandas.arrays.BooleanArray.interpolate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-booleanarray-interpolate-copy-true"></a>`pandas.arrays.BooleanArray.interpolate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-akima"></a>`pandas.arrays.BooleanArray.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-barycentric"></a>`pandas.arrays.BooleanArray.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-cubic"></a>`pandas.arrays.BooleanArray.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-cubicspline"></a>`pandas.arrays.BooleanArray.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-from-derivatives"></a>`pandas.arrays.BooleanArray.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-index"></a>`pandas.arrays.BooleanArray.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-krogh"></a>`pandas.arrays.BooleanArray.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-linear"></a>`pandas.arrays.BooleanArray.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-nearest"></a>`pandas.arrays.BooleanArray.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-pchip"></a>`pandas.arrays.BooleanArray.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-piecewise-polynomial"></a>`pandas.arrays.BooleanArray.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-polynomial"></a>`pandas.arrays.BooleanArray.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-quadratic"></a>`pandas.arrays.BooleanArray.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-slinear"></a>`pandas.arrays.BooleanArray.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-spline"></a>`pandas.arrays.BooleanArray.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-time"></a>`pandas.arrays.BooleanArray.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-values"></a>`pandas.arrays.BooleanArray.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-booleanarray-interpolate-method-zero"></a>`pandas.arrays.BooleanArray.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-arrays-booleanarray-kurt"></a>

## [`pandas.arrays.BooleanArray.kurt`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-kurt)

- [ ] <a id="arrays-booleanarray-kurt-skipna-false"></a>`pandas.arrays.BooleanArray.kurt(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-kurt-skipna-true"></a>`pandas.arrays.BooleanArray.kurt(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-map"></a>

## [`pandas.arrays.BooleanArray.map`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-map)

- [ ] <a id="arrays-booleanarray-map-na-action-ignore"></a>`pandas.arrays.BooleanArray.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="arrays-booleanarray-map-na-action-none"></a>`pandas.arrays.BooleanArray.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-arrays-booleanarray-max"></a>

## [`pandas.arrays.BooleanArray.max`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-max)

- [ ] <a id="arrays-booleanarray-max-skipna-false"></a>`pandas.arrays.BooleanArray.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-max-skipna-true"></a>`pandas.arrays.BooleanArray.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-mean"></a>

## [`pandas.arrays.BooleanArray.mean`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-mean)

- [ ] <a id="arrays-booleanarray-mean-skipna-false"></a>`pandas.arrays.BooleanArray.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-mean-skipna-true"></a>`pandas.arrays.BooleanArray.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-median"></a>

## [`pandas.arrays.BooleanArray.median`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-median)

- [ ] <a id="arrays-booleanarray-median-skipna-false"></a>`pandas.arrays.BooleanArray.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-median-skipna-true"></a>`pandas.arrays.BooleanArray.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-min"></a>

## [`pandas.arrays.BooleanArray.min`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-min)

- [ ] <a id="arrays-booleanarray-min-skipna-false"></a>`pandas.arrays.BooleanArray.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-min-skipna-true"></a>`pandas.arrays.BooleanArray.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-prod"></a>

## [`pandas.arrays.BooleanArray.prod`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-prod)

- [ ] <a id="arrays-booleanarray-prod-skipna-false"></a>`pandas.arrays.BooleanArray.prod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-prod-skipna-true"></a>`pandas.arrays.BooleanArray.prod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-ravel"></a>

## [`pandas.arrays.BooleanArray.ravel`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-ravel)

- [ ] <a id="arrays-booleanarray-ravel-order-a"></a>`pandas.arrays.BooleanArray.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="arrays-booleanarray-ravel-order-c"></a>`pandas.arrays.BooleanArray.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="arrays-booleanarray-ravel-order-f"></a>`pandas.arrays.BooleanArray.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="arrays-booleanarray-ravel-order-k"></a>`pandas.arrays.BooleanArray.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="arrays-booleanarray-ravel-order-none"></a>`pandas.arrays.BooleanArray.ravel(order=None)` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring

<a id="section-pandas-arrays-booleanarray-searchsorted"></a>

## [`pandas.arrays.BooleanArray.searchsorted`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-searchsorted)

- [ ] <a id="arrays-booleanarray-searchsorted-side-left"></a>`pandas.arrays.BooleanArray.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="arrays-booleanarray-searchsorted-side-right"></a>`pandas.arrays.BooleanArray.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-arrays-booleanarray-sem"></a>

## [`pandas.arrays.BooleanArray.sem`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-sem)

- [ ] <a id="arrays-booleanarray-sem-skipna-false"></a>`pandas.arrays.BooleanArray.sem(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-sem-skipna-true"></a>`pandas.arrays.BooleanArray.sem(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-skew"></a>

## [`pandas.arrays.BooleanArray.skew`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-skew)

- [ ] <a id="arrays-booleanarray-skew-skipna-false"></a>`pandas.arrays.BooleanArray.skew(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-skew-skipna-true"></a>`pandas.arrays.BooleanArray.skew(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-sort"></a>

## [`pandas.arrays.BooleanArray.sort`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-sort)

- [ ] <a id="arrays-booleanarray-sort-ascending-false"></a>`pandas.arrays.BooleanArray.sort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-booleanarray-sort-ascending-true"></a>`pandas.arrays.BooleanArray.sort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-booleanarray-sort-kind-heapsort"></a>`pandas.arrays.BooleanArray.sort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-booleanarray-sort-kind-mergesort"></a>`pandas.arrays.BooleanArray.sort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-booleanarray-sort-kind-quicksort"></a>`pandas.arrays.BooleanArray.sort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-booleanarray-sort-kind-stable"></a>`pandas.arrays.BooleanArray.sort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-booleanarray-sort-na-position-first"></a>`pandas.arrays.BooleanArray.sort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-booleanarray-sort-na-position-last"></a>`pandas.arrays.BooleanArray.sort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-booleanarray-std"></a>

## [`pandas.arrays.BooleanArray.std`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-std)

- [ ] <a id="arrays-booleanarray-std-skipna-false"></a>`pandas.arrays.BooleanArray.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-std-skipna-true"></a>`pandas.arrays.BooleanArray.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-sum"></a>

## [`pandas.arrays.BooleanArray.sum`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-sum)

- [ ] <a id="arrays-booleanarray-sum-skipna-false"></a>`pandas.arrays.BooleanArray.sum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-sum-skipna-true"></a>`pandas.arrays.BooleanArray.sum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-take"></a>

## [`pandas.arrays.BooleanArray.take`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-take)

- [ ] <a id="arrays-booleanarray-take-allow-fill-false"></a>`pandas.arrays.BooleanArray.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-booleanarray-take-allow-fill-true"></a>`pandas.arrays.BooleanArray.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-booleanarray-take-fill-value-false"></a>`pandas.arrays.BooleanArray.take(fill_value=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-booleanarray-take-fill-value-none"></a>`pandas.arrays.BooleanArray.take(fill_value=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-booleanarray-take-fill-value-true"></a>`pandas.arrays.BooleanArray.take(fill_value=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-booleanarray-to-numpy"></a>

## [`pandas.arrays.BooleanArray.to_numpy`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-to-numpy)

- [ ] <a id="arrays-booleanarray-to-numpy-copy-false"></a>`pandas.arrays.BooleanArray.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-booleanarray-to-numpy-copy-true"></a>`pandas.arrays.BooleanArray.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-value-counts"></a>

## [`pandas.arrays.BooleanArray.value_counts`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-value-counts)

- [ ] <a id="arrays-booleanarray-value-counts-dropna-false"></a>`pandas.arrays.BooleanArray.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="arrays-booleanarray-value-counts-dropna-true"></a>`pandas.arrays.BooleanArray.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-arrays-booleanarray-var"></a>

## [`pandas.arrays.BooleanArray.var`](../../objects/arrays/BooleanArray.md#arrays-booleanarray-var)

- [ ] <a id="arrays-booleanarray-var-skipna-false"></a>`pandas.arrays.BooleanArray.var(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-booleanarray-var-skipna-true"></a>`pandas.arrays.BooleanArray.var(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-categorical"></a>

## [`pandas.arrays.Categorical`](../../modules/pandas.arrays.md#arrays-categorical)

- [ ] <a id="arrays-categorical-copy-false"></a>`pandas.arrays.Categorical(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-categorical-copy-true"></a>`pandas.arrays.Categorical(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-categorical-ordered-false"></a>`pandas.arrays.Categorical(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="arrays-categorical-ordered-true"></a>`pandas.arrays.Categorical(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-arrays-datetimearray-accumulate"></a>

## [`pandas.arrays.DatetimeArray._accumulate`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-accumulate)

- [ ] <a id="arrays-datetimearray-accumulate-skipna-false"></a>`pandas.arrays.DatetimeArray._accumulate(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-datetimearray-accumulate-skipna-true"></a>`pandas.arrays.DatetimeArray._accumulate(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-formatter"></a>

## [`pandas.arrays.DatetimeArray._formatter`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-formatter)

- [ ] <a id="arrays-datetimearray-formatter-boxed-false"></a>`pandas.arrays.DatetimeArray._formatter(boxed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-datetimearray-formatter-boxed-true"></a>`pandas.arrays.DatetimeArray._formatter(boxed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-from-sequence"></a>

## [`pandas.arrays.DatetimeArray._from_sequence`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-from-sequence)

- [ ] <a id="arrays-datetimearray-from-sequence-copy-false"></a>`pandas.arrays.DatetimeArray._from_sequence(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-datetimearray-from-sequence-copy-true"></a>`pandas.arrays.DatetimeArray._from_sequence(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-from-sequence-of-strings"></a>

## [`pandas.arrays.DatetimeArray._from_sequence_of_strings`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-from-sequence-of-strings)

- [ ] <a id="arrays-datetimearray-from-sequence-of-strings-copy-false"></a>`pandas.arrays.DatetimeArray._from_sequence_of_strings(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-datetimearray-from-sequence-of-strings-copy-true"></a>`pandas.arrays.DatetimeArray._from_sequence_of_strings(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-hash-pandas-object"></a>

## [`pandas.arrays.DatetimeArray._hash_pandas_object`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-hash-pandas-object)

- [ ] <a id="arrays-datetimearray-hash-pandas-object-categorize-false"></a>`pandas.arrays.DatetimeArray._hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-datetimearray-hash-pandas-object-categorize-true"></a>`pandas.arrays.DatetimeArray._hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-datetimearray-pad-or-backfill"></a>

## [`pandas.arrays.DatetimeArray._pad_or_backfill`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-pad-or-backfill)

- [ ] <a id="arrays-datetimearray-pad-or-backfill-copy-false"></a>`pandas.arrays.DatetimeArray._pad_or_backfill(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-datetimearray-pad-or-backfill-copy-true"></a>`pandas.arrays.DatetimeArray._pad_or_backfill(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-datetimearray-pad-or-backfill-limit-area-inside"></a>`pandas.arrays.DatetimeArray._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-datetimearray-pad-or-backfill-limit-area-outside"></a>`pandas.arrays.DatetimeArray._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-datetimearray-pad-or-backfill-limit-area-none"></a>`pandas.arrays.DatetimeArray._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-datetimearray-pad-or-backfill-method-backfill"></a>`pandas.arrays.DatetimeArray._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-datetimearray-pad-or-backfill-method-bfill"></a>`pandas.arrays.DatetimeArray._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-datetimearray-pad-or-backfill-method-ffill"></a>`pandas.arrays.DatetimeArray._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-datetimearray-pad-or-backfill-method-pad"></a>`pandas.arrays.DatetimeArray._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-arrays-datetimearray-reduce"></a>

## [`pandas.arrays.DatetimeArray._reduce`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-reduce-2)

- [ ] <a id="arrays-datetimearray-reduce-keepdims-false"></a>`pandas.arrays.DatetimeArray._reduce(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-datetimearray-reduce-keepdims-true"></a>`pandas.arrays.DatetimeArray._reduce(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-datetimearray-reduce-skipna-false"></a>`pandas.arrays.DatetimeArray._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-datetimearray-reduce-skipna-true"></a>`pandas.arrays.DatetimeArray._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-all"></a>

## [`pandas.arrays.DatetimeArray.all`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-all)

- [ ] <a id="arrays-datetimearray-all-skipna-false"></a>`pandas.arrays.DatetimeArray.all(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-datetimearray-all-skipna-true"></a>`pandas.arrays.DatetimeArray.all(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-any"></a>

## [`pandas.arrays.DatetimeArray.any`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-any)

- [ ] <a id="arrays-datetimearray-any-skipna-false"></a>`pandas.arrays.DatetimeArray.any(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-datetimearray-any-skipna-true"></a>`pandas.arrays.DatetimeArray.any(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-argmax"></a>

## [`pandas.arrays.DatetimeArray.argmax`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-argmax)

- [ ] <a id="arrays-datetimearray-argmax-skipna-false"></a>`pandas.arrays.DatetimeArray.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-datetimearray-argmax-skipna-true"></a>`pandas.arrays.DatetimeArray.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-argmin"></a>

## [`pandas.arrays.DatetimeArray.argmin`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-argmin)

- [ ] <a id="arrays-datetimearray-argmin-skipna-false"></a>`pandas.arrays.DatetimeArray.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-datetimearray-argmin-skipna-true"></a>`pandas.arrays.DatetimeArray.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-argsort"></a>

## [`pandas.arrays.DatetimeArray.argsort`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-argsort)

- [ ] <a id="arrays-datetimearray-argsort-ascending-false"></a>`pandas.arrays.DatetimeArray.argsort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-datetimearray-argsort-ascending-true"></a>`pandas.arrays.DatetimeArray.argsort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-datetimearray-argsort-kind-heapsort"></a>`pandas.arrays.DatetimeArray.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-datetimearray-argsort-kind-mergesort"></a>`pandas.arrays.DatetimeArray.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-datetimearray-argsort-kind-quicksort"></a>`pandas.arrays.DatetimeArray.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-datetimearray-argsort-kind-stable"></a>`pandas.arrays.DatetimeArray.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-datetimearray-argsort-na-position-first"></a>`pandas.arrays.DatetimeArray.argsort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-datetimearray-argsort-na-position-last"></a>`pandas.arrays.DatetimeArray.argsort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-datetimearray-as-unit"></a>

## [`pandas.arrays.DatetimeArray.as_unit`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-as-unit)

- [ ] <a id="arrays-datetimearray-as-unit-round-ok-false"></a>`pandas.arrays.DatetimeArray.as_unit(round_ok=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-datetimearray-as-unit-round-ok-true"></a>`pandas.arrays.DatetimeArray.as_unit(round_ok=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-datetimearray-as-unit-unit-ms"></a>`pandas.arrays.DatetimeArray.as_unit(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="arrays-datetimearray-as-unit-unit-ns"></a>`pandas.arrays.DatetimeArray.as_unit(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="arrays-datetimearray-as-unit-unit-s"></a>`pandas.arrays.DatetimeArray.as_unit(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="arrays-datetimearray-as-unit-unit-us"></a>`pandas.arrays.DatetimeArray.as_unit(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation

<a id="section-pandas-arrays-datetimearray-astype"></a>

## [`pandas.arrays.DatetimeArray.astype`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-astype)

- [ ] <a id="arrays-datetimearray-astype-copy-false"></a>`pandas.arrays.DatetimeArray.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-datetimearray-astype-copy-true"></a>`pandas.arrays.DatetimeArray.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-ceil"></a>

## [`pandas.arrays.DatetimeArray.ceil`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-ceil)

- [ ] <a id="arrays-datetimearray-ceil-ambiguous-nat"></a>`pandas.arrays.DatetimeArray.ceil(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-ceil-ambiguous-infer"></a>`pandas.arrays.DatetimeArray.ceil(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-ceil-ambiguous-raise"></a>`pandas.arrays.DatetimeArray.ceil(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-ceil-ambiguous-false"></a>`pandas.arrays.DatetimeArray.ceil(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-ceil-ambiguous-true"></a>`pandas.arrays.DatetimeArray.ceil(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-ceil-nonexistent-nat"></a>`pandas.arrays.DatetimeArray.ceil(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-ceil-nonexistent-raise"></a>`pandas.arrays.DatetimeArray.ceil(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-ceil-nonexistent-shift-backward"></a>`pandas.arrays.DatetimeArray.ceil(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-ceil-nonexistent-shift-forward"></a>`pandas.arrays.DatetimeArray.ceil(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation

<a id="section-pandas-arrays-datetimearray-duplicated"></a>

## [`pandas.arrays.DatetimeArray.duplicated`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-duplicated)

- [ ] <a id="arrays-datetimearray-duplicated-keep-first"></a>`pandas.arrays.DatetimeArray.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-datetimearray-duplicated-keep-last"></a>`pandas.arrays.DatetimeArray.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-datetimearray-duplicated-keep-false"></a>`pandas.arrays.DatetimeArray.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-arrays-datetimearray-factorize"></a>

## [`pandas.arrays.DatetimeArray.factorize`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-factorize)

- [ ] <a id="arrays-datetimearray-factorize-sort-false"></a>`pandas.arrays.DatetimeArray.factorize(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-datetimearray-factorize-sort-true"></a>`pandas.arrays.DatetimeArray.factorize(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-datetimearray-factorize-use-na-sentinel-false"></a>`pandas.arrays.DatetimeArray.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="arrays-datetimearray-factorize-use-na-sentinel-true"></a>`pandas.arrays.DatetimeArray.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-fillna"></a>

## [`pandas.arrays.DatetimeArray.fillna`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-fillna)

- [ ] <a id="arrays-datetimearray-fillna-copy-false"></a>`pandas.arrays.DatetimeArray.fillna(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-datetimearray-fillna-copy-true"></a>`pandas.arrays.DatetimeArray.fillna(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-floor"></a>

## [`pandas.arrays.DatetimeArray.floor`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-floor)

- [ ] <a id="arrays-datetimearray-floor-ambiguous-nat"></a>`pandas.arrays.DatetimeArray.floor(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-floor-ambiguous-infer"></a>`pandas.arrays.DatetimeArray.floor(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-floor-ambiguous-raise"></a>`pandas.arrays.DatetimeArray.floor(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-floor-ambiguous-false"></a>`pandas.arrays.DatetimeArray.floor(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-floor-ambiguous-true"></a>`pandas.arrays.DatetimeArray.floor(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-floor-nonexistent-nat"></a>`pandas.arrays.DatetimeArray.floor(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-floor-nonexistent-raise"></a>`pandas.arrays.DatetimeArray.floor(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-floor-nonexistent-shift-backward"></a>`pandas.arrays.DatetimeArray.floor(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-floor-nonexistent-shift-forward"></a>`pandas.arrays.DatetimeArray.floor(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation

<a id="section-pandas-arrays-datetimearray-interpolate"></a>

## [`pandas.arrays.DatetimeArray.interpolate`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-interpolate)

- [ ] <a id="arrays-datetimearray-interpolate-copy-false"></a>`pandas.arrays.DatetimeArray.interpolate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-datetimearray-interpolate-copy-true"></a>`pandas.arrays.DatetimeArray.interpolate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-akima"></a>`pandas.arrays.DatetimeArray.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-barycentric"></a>`pandas.arrays.DatetimeArray.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-cubic"></a>`pandas.arrays.DatetimeArray.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-cubicspline"></a>`pandas.arrays.DatetimeArray.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-from-derivatives"></a>`pandas.arrays.DatetimeArray.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-index"></a>`pandas.arrays.DatetimeArray.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-krogh"></a>`pandas.arrays.DatetimeArray.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-linear"></a>`pandas.arrays.DatetimeArray.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-nearest"></a>`pandas.arrays.DatetimeArray.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-pchip"></a>`pandas.arrays.DatetimeArray.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-piecewise-polynomial"></a>`pandas.arrays.DatetimeArray.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-polynomial"></a>`pandas.arrays.DatetimeArray.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-quadratic"></a>`pandas.arrays.DatetimeArray.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-slinear"></a>`pandas.arrays.DatetimeArray.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-spline"></a>`pandas.arrays.DatetimeArray.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-time"></a>`pandas.arrays.DatetimeArray.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-values"></a>`pandas.arrays.DatetimeArray.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-datetimearray-interpolate-method-zero"></a>`pandas.arrays.DatetimeArray.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-arrays-datetimearray-map"></a>

## [`pandas.arrays.DatetimeArray.map`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-map)

- [ ] <a id="arrays-datetimearray-map-na-action-ignore"></a>`pandas.arrays.DatetimeArray.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="arrays-datetimearray-map-na-action-none"></a>`pandas.arrays.DatetimeArray.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-arrays-datetimearray-max"></a>

## [`pandas.arrays.DatetimeArray.max`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-max)

- [ ] <a id="arrays-datetimearray-max-skipna-false"></a>`pandas.arrays.DatetimeArray.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-datetimearray-max-skipna-true"></a>`pandas.arrays.DatetimeArray.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-mean"></a>

## [`pandas.arrays.DatetimeArray.mean`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-mean)

- [ ] <a id="arrays-datetimearray-mean-skipna-false"></a>`pandas.arrays.DatetimeArray.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-datetimearray-mean-skipna-true"></a>`pandas.arrays.DatetimeArray.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-median"></a>

## [`pandas.arrays.DatetimeArray.median`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-median)

- [ ] <a id="arrays-datetimearray-median-skipna-false"></a>`pandas.arrays.DatetimeArray.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-datetimearray-median-skipna-true"></a>`pandas.arrays.DatetimeArray.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-min"></a>

## [`pandas.arrays.DatetimeArray.min`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-min)

- [ ] <a id="arrays-datetimearray-min-skipna-false"></a>`pandas.arrays.DatetimeArray.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-datetimearray-min-skipna-true"></a>`pandas.arrays.DatetimeArray.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-round"></a>

## [`pandas.arrays.DatetimeArray.round`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-round)

- [ ] <a id="arrays-datetimearray-round-ambiguous-nat"></a>`pandas.arrays.DatetimeArray.round(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-round-ambiguous-infer"></a>`pandas.arrays.DatetimeArray.round(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-round-ambiguous-raise"></a>`pandas.arrays.DatetimeArray.round(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-round-ambiguous-false"></a>`pandas.arrays.DatetimeArray.round(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-round-ambiguous-true"></a>`pandas.arrays.DatetimeArray.round(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-round-nonexistent-nat"></a>`pandas.arrays.DatetimeArray.round(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-round-nonexistent-raise"></a>`pandas.arrays.DatetimeArray.round(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-round-nonexistent-shift-backward"></a>`pandas.arrays.DatetimeArray.round(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-round-nonexistent-shift-forward"></a>`pandas.arrays.DatetimeArray.round(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation

<a id="section-pandas-arrays-datetimearray-searchsorted"></a>

## [`pandas.arrays.DatetimeArray.searchsorted`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-searchsorted)

- [ ] <a id="arrays-datetimearray-searchsorted-side-left"></a>`pandas.arrays.DatetimeArray.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="arrays-datetimearray-searchsorted-side-right"></a>`pandas.arrays.DatetimeArray.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-arrays-datetimearray-sort"></a>

## [`pandas.arrays.DatetimeArray.sort`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-sort)

- [ ] <a id="arrays-datetimearray-sort-ascending-false"></a>`pandas.arrays.DatetimeArray.sort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-datetimearray-sort-ascending-true"></a>`pandas.arrays.DatetimeArray.sort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-datetimearray-sort-kind-heapsort"></a>`pandas.arrays.DatetimeArray.sort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-datetimearray-sort-kind-mergesort"></a>`pandas.arrays.DatetimeArray.sort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-datetimearray-sort-kind-quicksort"></a>`pandas.arrays.DatetimeArray.sort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-datetimearray-sort-kind-stable"></a>`pandas.arrays.DatetimeArray.sort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-datetimearray-sort-na-position-first"></a>`pandas.arrays.DatetimeArray.sort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-datetimearray-sort-na-position-last"></a>`pandas.arrays.DatetimeArray.sort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-datetimearray-std"></a>

## [`pandas.arrays.DatetimeArray.std`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-std)

- [ ] <a id="arrays-datetimearray-std-keepdims-false"></a>`pandas.arrays.DatetimeArray.std(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-datetimearray-std-keepdims-true"></a>`pandas.arrays.DatetimeArray.std(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-datetimearray-std-skipna-false"></a>`pandas.arrays.DatetimeArray.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-datetimearray-std-skipna-true"></a>`pandas.arrays.DatetimeArray.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-take"></a>

## [`pandas.arrays.DatetimeArray.take`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-take)

- [ ] <a id="arrays-datetimearray-take-allow-fill-false"></a>`pandas.arrays.DatetimeArray.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-datetimearray-take-allow-fill-true"></a>`pandas.arrays.DatetimeArray.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-to-numpy"></a>

## [`pandas.arrays.DatetimeArray.to_numpy`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-to-numpy)

- [ ] <a id="arrays-datetimearray-to-numpy-copy-false"></a>`pandas.arrays.DatetimeArray.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-datetimearray-to-numpy-copy-true"></a>`pandas.arrays.DatetimeArray.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-tz-localize"></a>

## [`pandas.arrays.DatetimeArray.tz_localize`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-tz-localize)

- [ ] <a id="arrays-datetimearray-tz-localize-ambiguous-nat"></a>`pandas.arrays.DatetimeArray.tz_localize(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-tz-localize-ambiguous-infer"></a>`pandas.arrays.DatetimeArray.tz_localize(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-tz-localize-ambiguous-raise"></a>`pandas.arrays.DatetimeArray.tz_localize(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-tz-localize-ambiguous-false"></a>`pandas.arrays.DatetimeArray.tz_localize(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-tz-localize-ambiguous-true"></a>`pandas.arrays.DatetimeArray.tz_localize(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-tz-localize-nonexistent-nat"></a>`pandas.arrays.DatetimeArray.tz_localize(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-tz-localize-nonexistent-raise"></a>`pandas.arrays.DatetimeArray.tz_localize(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-tz-localize-nonexistent-shift-backward"></a>`pandas.arrays.DatetimeArray.tz_localize(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-datetimearray-tz-localize-nonexistent-shift-forward"></a>`pandas.arrays.DatetimeArray.tz_localize(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation

<a id="section-pandas-arrays-datetimearray-value-counts"></a>

## [`pandas.arrays.DatetimeArray.value_counts`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-value-counts)

- [ ] <a id="arrays-datetimearray-value-counts-dropna-false"></a>`pandas.arrays.DatetimeArray.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="arrays-datetimearray-value-counts-dropna-true"></a>`pandas.arrays.DatetimeArray.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-arrays-datetimearray-view"></a>

## [`pandas.arrays.DatetimeArray.view`](../../objects/arrays/DatetimeArray.md#arrays-datetimearray-view)

- [ ] <a id="arrays-datetimearray-view-dtype-m8-ns"></a>`pandas.arrays.DatetimeArray.view(dtype='M8[ns]')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. declaration
- [ ] <a id="arrays-datetimearray-view-dtype-m8-ns-2"></a>`pandas.arrays.DatetimeArray.view(dtype='m8[ns]')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. declaration
- [ ] <a id="arrays-datetimearray-view-dtype-none"></a>`pandas.arrays.DatetimeArray.view(dtype=None)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-arrays-floatingarray-array"></a>

## [`pandas.arrays.FloatingArray.__array__`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-array)

- [ ] <a id="arrays-floatingarray-array-copy-false"></a>`pandas.arrays.FloatingArray.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-floatingarray-array-copy-none"></a>`pandas.arrays.FloatingArray.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-floatingarray-array-copy-true"></a>`pandas.arrays.FloatingArray.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-arrays-floatingarray-accumulate"></a>

## [`pandas.arrays.FloatingArray._accumulate`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-accumulate)

- [ ] <a id="arrays-floatingarray-accumulate-skipna-false"></a>`pandas.arrays.FloatingArray._accumulate(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-accumulate-skipna-true"></a>`pandas.arrays.FloatingArray._accumulate(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-formatter"></a>

## [`pandas.arrays.FloatingArray._formatter`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-formatter)

- [ ] <a id="arrays-floatingarray-formatter-boxed-false"></a>`pandas.arrays.FloatingArray._formatter(boxed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-floatingarray-formatter-boxed-true"></a>`pandas.arrays.FloatingArray._formatter(boxed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-from-sequence"></a>

## [`pandas.arrays.FloatingArray._from_sequence`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-from-sequence)

- [ ] <a id="arrays-floatingarray-from-sequence-copy-false"></a>`pandas.arrays.FloatingArray._from_sequence(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-floatingarray-from-sequence-copy-true"></a>`pandas.arrays.FloatingArray._from_sequence(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-from-sequence-of-strings"></a>

## [`pandas.arrays.FloatingArray._from_sequence_of_strings`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-from-sequence-of-strings)

- [ ] <a id="arrays-floatingarray-from-sequence-of-strings-copy-false"></a>`pandas.arrays.FloatingArray._from_sequence_of_strings(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-floatingarray-from-sequence-of-strings-copy-true"></a>`pandas.arrays.FloatingArray._from_sequence_of_strings(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-hash-pandas-object"></a>

## [`pandas.arrays.FloatingArray._hash_pandas_object`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-hash-pandas-object)

- [ ] <a id="arrays-floatingarray-hash-pandas-object-categorize-false"></a>`pandas.arrays.FloatingArray._hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-floatingarray-hash-pandas-object-categorize-true"></a>`pandas.arrays.FloatingArray._hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-floatingarray-pad-or-backfill"></a>

## [`pandas.arrays.FloatingArray._pad_or_backfill`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-pad-or-backfill)

- [ ] <a id="arrays-floatingarray-pad-or-backfill-copy-false"></a>`pandas.arrays.FloatingArray._pad_or_backfill(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-floatingarray-pad-or-backfill-copy-true"></a>`pandas.arrays.FloatingArray._pad_or_backfill(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-floatingarray-pad-or-backfill-limit-area-inside"></a>`pandas.arrays.FloatingArray._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-floatingarray-pad-or-backfill-limit-area-outside"></a>`pandas.arrays.FloatingArray._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-floatingarray-pad-or-backfill-limit-area-none"></a>`pandas.arrays.FloatingArray._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-floatingarray-pad-or-backfill-method-backfill"></a>`pandas.arrays.FloatingArray._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-floatingarray-pad-or-backfill-method-bfill"></a>`pandas.arrays.FloatingArray._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-floatingarray-pad-or-backfill-method-ffill"></a>`pandas.arrays.FloatingArray._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-floatingarray-pad-or-backfill-method-pad"></a>`pandas.arrays.FloatingArray._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-arrays-floatingarray-reduce"></a>

## [`pandas.arrays.FloatingArray._reduce`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-reduce)

- [ ] <a id="arrays-floatingarray-reduce-keepdims-false"></a>`pandas.arrays.FloatingArray._reduce(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-floatingarray-reduce-keepdims-true"></a>`pandas.arrays.FloatingArray._reduce(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-floatingarray-reduce-skipna-false"></a>`pandas.arrays.FloatingArray._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-reduce-skipna-true"></a>`pandas.arrays.FloatingArray._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-all"></a>

## [`pandas.arrays.FloatingArray.all`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-all)

- [ ] <a id="arrays-floatingarray-all-skipna-false"></a>`pandas.arrays.FloatingArray.all(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration
- [ ] <a id="arrays-floatingarray-all-skipna-true"></a>`pandas.arrays.FloatingArray.all(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration

<a id="section-pandas-arrays-floatingarray-any"></a>

## [`pandas.arrays.FloatingArray.any`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-any)

- [ ] <a id="arrays-floatingarray-any-skipna-false"></a>`pandas.arrays.FloatingArray.any(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration
- [ ] <a id="arrays-floatingarray-any-skipna-true"></a>`pandas.arrays.FloatingArray.any(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration

<a id="section-pandas-arrays-floatingarray-argmax"></a>

## [`pandas.arrays.FloatingArray.argmax`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-argmax)

- [ ] <a id="arrays-floatingarray-argmax-skipna-false"></a>`pandas.arrays.FloatingArray.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-argmax-skipna-true"></a>`pandas.arrays.FloatingArray.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-argmin"></a>

## [`pandas.arrays.FloatingArray.argmin`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-argmin)

- [ ] <a id="arrays-floatingarray-argmin-skipna-false"></a>`pandas.arrays.FloatingArray.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-argmin-skipna-true"></a>`pandas.arrays.FloatingArray.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-argsort"></a>

## [`pandas.arrays.FloatingArray.argsort`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-argsort)

- [ ] <a id="arrays-floatingarray-argsort-ascending-false"></a>`pandas.arrays.FloatingArray.argsort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-floatingarray-argsort-ascending-true"></a>`pandas.arrays.FloatingArray.argsort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-floatingarray-argsort-kind-heapsort"></a>`pandas.arrays.FloatingArray.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-floatingarray-argsort-kind-mergesort"></a>`pandas.arrays.FloatingArray.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-floatingarray-argsort-kind-quicksort"></a>`pandas.arrays.FloatingArray.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-floatingarray-argsort-kind-stable"></a>`pandas.arrays.FloatingArray.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-floatingarray-argsort-na-position-first"></a>`pandas.arrays.FloatingArray.argsort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-floatingarray-argsort-na-position-last"></a>`pandas.arrays.FloatingArray.argsort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-floatingarray-astype"></a>

## [`pandas.arrays.FloatingArray.astype`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-astype)

- [ ] <a id="arrays-floatingarray-astype-copy-false"></a>`pandas.arrays.FloatingArray.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, declaration
- [ ] <a id="arrays-floatingarray-astype-copy-true"></a>`pandas.arrays.FloatingArray.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, declaration

<a id="section-pandas-arrays-floatingarray-duplicated"></a>

## [`pandas.arrays.FloatingArray.duplicated`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-duplicated)

- [ ] <a id="arrays-floatingarray-duplicated-keep-first"></a>`pandas.arrays.FloatingArray.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-floatingarray-duplicated-keep-last"></a>`pandas.arrays.FloatingArray.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-floatingarray-duplicated-keep-false"></a>`pandas.arrays.FloatingArray.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-arrays-floatingarray-factorize"></a>

## [`pandas.arrays.FloatingArray.factorize`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-factorize)

- [ ] <a id="arrays-floatingarray-factorize-use-na-sentinel-false"></a>`pandas.arrays.FloatingArray.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="arrays-floatingarray-factorize-use-na-sentinel-true"></a>`pandas.arrays.FloatingArray.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-fillna"></a>

## [`pandas.arrays.FloatingArray.fillna`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-fillna)

- [ ] <a id="arrays-floatingarray-fillna-copy-false"></a>`pandas.arrays.FloatingArray.fillna(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-floatingarray-fillna-copy-true"></a>`pandas.arrays.FloatingArray.fillna(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-interpolate"></a>

## [`pandas.arrays.FloatingArray.interpolate`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-interpolate)

- [ ] <a id="arrays-floatingarray-interpolate-copy-false"></a>`pandas.arrays.FloatingArray.interpolate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-floatingarray-interpolate-copy-true"></a>`pandas.arrays.FloatingArray.interpolate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-akima"></a>`pandas.arrays.FloatingArray.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-barycentric"></a>`pandas.arrays.FloatingArray.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-cubic"></a>`pandas.arrays.FloatingArray.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-cubicspline"></a>`pandas.arrays.FloatingArray.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-from-derivatives"></a>`pandas.arrays.FloatingArray.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-index"></a>`pandas.arrays.FloatingArray.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-krogh"></a>`pandas.arrays.FloatingArray.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-linear"></a>`pandas.arrays.FloatingArray.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-nearest"></a>`pandas.arrays.FloatingArray.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-pchip"></a>`pandas.arrays.FloatingArray.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-piecewise-polynomial"></a>`pandas.arrays.FloatingArray.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-polynomial"></a>`pandas.arrays.FloatingArray.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-quadratic"></a>`pandas.arrays.FloatingArray.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-slinear"></a>`pandas.arrays.FloatingArray.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-spline"></a>`pandas.arrays.FloatingArray.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-time"></a>`pandas.arrays.FloatingArray.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-values"></a>`pandas.arrays.FloatingArray.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-floatingarray-interpolate-method-zero"></a>`pandas.arrays.FloatingArray.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-arrays-floatingarray-kurt"></a>

## [`pandas.arrays.FloatingArray.kurt`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-kurt)

- [ ] <a id="arrays-floatingarray-kurt-skipna-false"></a>`pandas.arrays.FloatingArray.kurt(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-kurt-skipna-true"></a>`pandas.arrays.FloatingArray.kurt(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-map"></a>

## [`pandas.arrays.FloatingArray.map`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-map)

- [ ] <a id="arrays-floatingarray-map-na-action-ignore"></a>`pandas.arrays.FloatingArray.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="arrays-floatingarray-map-na-action-none"></a>`pandas.arrays.FloatingArray.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-arrays-floatingarray-max"></a>

## [`pandas.arrays.FloatingArray.max`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-max)

- [ ] <a id="arrays-floatingarray-max-skipna-false"></a>`pandas.arrays.FloatingArray.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-max-skipna-true"></a>`pandas.arrays.FloatingArray.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-mean"></a>

## [`pandas.arrays.FloatingArray.mean`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-mean)

- [ ] <a id="arrays-floatingarray-mean-skipna-false"></a>`pandas.arrays.FloatingArray.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-mean-skipna-true"></a>`pandas.arrays.FloatingArray.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-median"></a>

## [`pandas.arrays.FloatingArray.median`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-median)

- [ ] <a id="arrays-floatingarray-median-skipna-false"></a>`pandas.arrays.FloatingArray.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-median-skipna-true"></a>`pandas.arrays.FloatingArray.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-min"></a>

## [`pandas.arrays.FloatingArray.min`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-min)

- [ ] <a id="arrays-floatingarray-min-skipna-false"></a>`pandas.arrays.FloatingArray.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-min-skipna-true"></a>`pandas.arrays.FloatingArray.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-prod"></a>

## [`pandas.arrays.FloatingArray.prod`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-prod)

- [ ] <a id="arrays-floatingarray-prod-skipna-false"></a>`pandas.arrays.FloatingArray.prod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-prod-skipna-true"></a>`pandas.arrays.FloatingArray.prod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-ravel"></a>

## [`pandas.arrays.FloatingArray.ravel`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-ravel)

- [ ] <a id="arrays-floatingarray-ravel-order-a"></a>`pandas.arrays.FloatingArray.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="arrays-floatingarray-ravel-order-c"></a>`pandas.arrays.FloatingArray.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="arrays-floatingarray-ravel-order-f"></a>`pandas.arrays.FloatingArray.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="arrays-floatingarray-ravel-order-k"></a>`pandas.arrays.FloatingArray.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="arrays-floatingarray-ravel-order-none"></a>`pandas.arrays.FloatingArray.ravel(order=None)` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring

<a id="section-pandas-arrays-floatingarray-searchsorted"></a>

## [`pandas.arrays.FloatingArray.searchsorted`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-searchsorted)

- [ ] <a id="arrays-floatingarray-searchsorted-side-left"></a>`pandas.arrays.FloatingArray.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="arrays-floatingarray-searchsorted-side-right"></a>`pandas.arrays.FloatingArray.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-arrays-floatingarray-sem"></a>

## [`pandas.arrays.FloatingArray.sem`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-sem)

- [ ] <a id="arrays-floatingarray-sem-skipna-false"></a>`pandas.arrays.FloatingArray.sem(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-sem-skipna-true"></a>`pandas.arrays.FloatingArray.sem(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-skew"></a>

## [`pandas.arrays.FloatingArray.skew`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-skew)

- [ ] <a id="arrays-floatingarray-skew-skipna-false"></a>`pandas.arrays.FloatingArray.skew(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-skew-skipna-true"></a>`pandas.arrays.FloatingArray.skew(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-sort"></a>

## [`pandas.arrays.FloatingArray.sort`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-sort)

- [ ] <a id="arrays-floatingarray-sort-ascending-false"></a>`pandas.arrays.FloatingArray.sort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-floatingarray-sort-ascending-true"></a>`pandas.arrays.FloatingArray.sort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-floatingarray-sort-kind-heapsort"></a>`pandas.arrays.FloatingArray.sort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-floatingarray-sort-kind-mergesort"></a>`pandas.arrays.FloatingArray.sort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-floatingarray-sort-kind-quicksort"></a>`pandas.arrays.FloatingArray.sort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-floatingarray-sort-kind-stable"></a>`pandas.arrays.FloatingArray.sort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-floatingarray-sort-na-position-first"></a>`pandas.arrays.FloatingArray.sort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-floatingarray-sort-na-position-last"></a>`pandas.arrays.FloatingArray.sort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-floatingarray-std"></a>

## [`pandas.arrays.FloatingArray.std`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-std)

- [ ] <a id="arrays-floatingarray-std-skipna-false"></a>`pandas.arrays.FloatingArray.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-std-skipna-true"></a>`pandas.arrays.FloatingArray.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-sum"></a>

## [`pandas.arrays.FloatingArray.sum`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-sum)

- [ ] <a id="arrays-floatingarray-sum-skipna-false"></a>`pandas.arrays.FloatingArray.sum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-sum-skipna-true"></a>`pandas.arrays.FloatingArray.sum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-take"></a>

## [`pandas.arrays.FloatingArray.take`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-take)

- [ ] <a id="arrays-floatingarray-take-allow-fill-false"></a>`pandas.arrays.FloatingArray.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-floatingarray-take-allow-fill-true"></a>`pandas.arrays.FloatingArray.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-floatingarray-take-fill-value-false"></a>`pandas.arrays.FloatingArray.take(fill_value=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-floatingarray-take-fill-value-none"></a>`pandas.arrays.FloatingArray.take(fill_value=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-floatingarray-take-fill-value-true"></a>`pandas.arrays.FloatingArray.take(fill_value=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-floatingarray-to-numpy"></a>

## [`pandas.arrays.FloatingArray.to_numpy`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-to-numpy)

- [ ] <a id="arrays-floatingarray-to-numpy-copy-false"></a>`pandas.arrays.FloatingArray.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-floatingarray-to-numpy-copy-true"></a>`pandas.arrays.FloatingArray.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-value-counts"></a>

## [`pandas.arrays.FloatingArray.value_counts`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-value-counts)

- [ ] <a id="arrays-floatingarray-value-counts-dropna-false"></a>`pandas.arrays.FloatingArray.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="arrays-floatingarray-value-counts-dropna-true"></a>`pandas.arrays.FloatingArray.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-arrays-floatingarray-var"></a>

## [`pandas.arrays.FloatingArray.var`](../../objects/arrays/FloatingArray.md#arrays-floatingarray-var)

- [ ] <a id="arrays-floatingarray-var-skipna-false"></a>`pandas.arrays.FloatingArray.var(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-floatingarray-var-skipna-true"></a>`pandas.arrays.FloatingArray.var(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-array"></a>

## [`pandas.arrays.IntegerArray.__array__`](../../objects/arrays/IntegerArray.md#arrays-integerarray-array)

- [ ] <a id="arrays-integerarray-array-copy-false"></a>`pandas.arrays.IntegerArray.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-integerarray-array-copy-none"></a>`pandas.arrays.IntegerArray.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-integerarray-array-copy-true"></a>`pandas.arrays.IntegerArray.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-arrays-integerarray-accumulate"></a>

## [`pandas.arrays.IntegerArray._accumulate`](../../objects/arrays/IntegerArray.md#arrays-integerarray-accumulate)

- [ ] <a id="arrays-integerarray-accumulate-skipna-false"></a>`pandas.arrays.IntegerArray._accumulate(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-accumulate-skipna-true"></a>`pandas.arrays.IntegerArray._accumulate(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-formatter"></a>

## [`pandas.arrays.IntegerArray._formatter`](../../objects/arrays/IntegerArray.md#arrays-integerarray-formatter)

- [ ] <a id="arrays-integerarray-formatter-boxed-false"></a>`pandas.arrays.IntegerArray._formatter(boxed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-integerarray-formatter-boxed-true"></a>`pandas.arrays.IntegerArray._formatter(boxed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-arrays-integerarray-from-sequence"></a>

## [`pandas.arrays.IntegerArray._from_sequence`](../../objects/arrays/IntegerArray.md#arrays-integerarray-from-sequence)

- [ ] <a id="arrays-integerarray-from-sequence-copy-false"></a>`pandas.arrays.IntegerArray._from_sequence(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-integerarray-from-sequence-copy-true"></a>`pandas.arrays.IntegerArray._from_sequence(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-integerarray-from-sequence-of-strings"></a>

## [`pandas.arrays.IntegerArray._from_sequence_of_strings`](../../objects/arrays/IntegerArray.md#arrays-integerarray-from-sequence-of-strings)

- [ ] <a id="arrays-integerarray-from-sequence-of-strings-copy-false"></a>`pandas.arrays.IntegerArray._from_sequence_of_strings(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-integerarray-from-sequence-of-strings-copy-true"></a>`pandas.arrays.IntegerArray._from_sequence_of_strings(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-integerarray-hash-pandas-object"></a>

## [`pandas.arrays.IntegerArray._hash_pandas_object`](../../objects/arrays/IntegerArray.md#arrays-integerarray-hash-pandas-object)

- [ ] <a id="arrays-integerarray-hash-pandas-object-categorize-false"></a>`pandas.arrays.IntegerArray._hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-integerarray-hash-pandas-object-categorize-true"></a>`pandas.arrays.IntegerArray._hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-integerarray-pad-or-backfill"></a>

## [`pandas.arrays.IntegerArray._pad_or_backfill`](../../objects/arrays/IntegerArray.md#arrays-integerarray-pad-or-backfill)

- [ ] <a id="arrays-integerarray-pad-or-backfill-copy-false"></a>`pandas.arrays.IntegerArray._pad_or_backfill(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-integerarray-pad-or-backfill-copy-true"></a>`pandas.arrays.IntegerArray._pad_or_backfill(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-integerarray-pad-or-backfill-limit-area-inside"></a>`pandas.arrays.IntegerArray._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-integerarray-pad-or-backfill-limit-area-outside"></a>`pandas.arrays.IntegerArray._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-integerarray-pad-or-backfill-limit-area-none"></a>`pandas.arrays.IntegerArray._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-integerarray-pad-or-backfill-method-backfill"></a>`pandas.arrays.IntegerArray._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-integerarray-pad-or-backfill-method-bfill"></a>`pandas.arrays.IntegerArray._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-integerarray-pad-or-backfill-method-ffill"></a>`pandas.arrays.IntegerArray._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-integerarray-pad-or-backfill-method-pad"></a>`pandas.arrays.IntegerArray._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-arrays-integerarray-reduce"></a>

## [`pandas.arrays.IntegerArray._reduce`](../../objects/arrays/IntegerArray.md#arrays-integerarray-reduce)

- [ ] <a id="arrays-integerarray-reduce-keepdims-false"></a>`pandas.arrays.IntegerArray._reduce(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-integerarray-reduce-keepdims-true"></a>`pandas.arrays.IntegerArray._reduce(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-integerarray-reduce-skipna-false"></a>`pandas.arrays.IntegerArray._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-reduce-skipna-true"></a>`pandas.arrays.IntegerArray._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-all"></a>

## [`pandas.arrays.IntegerArray.all`](../../objects/arrays/IntegerArray.md#arrays-integerarray-all)

- [ ] <a id="arrays-integerarray-all-skipna-false"></a>`pandas.arrays.IntegerArray.all(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration
- [ ] <a id="arrays-integerarray-all-skipna-true"></a>`pandas.arrays.IntegerArray.all(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration

<a id="section-pandas-arrays-integerarray-any"></a>

## [`pandas.arrays.IntegerArray.any`](../../objects/arrays/IntegerArray.md#arrays-integerarray-any)

- [ ] <a id="arrays-integerarray-any-skipna-false"></a>`pandas.arrays.IntegerArray.any(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration
- [ ] <a id="arrays-integerarray-any-skipna-true"></a>`pandas.arrays.IntegerArray.any(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration

<a id="section-pandas-arrays-integerarray-argmax"></a>

## [`pandas.arrays.IntegerArray.argmax`](../../objects/arrays/IntegerArray.md#arrays-integerarray-argmax)

- [ ] <a id="arrays-integerarray-argmax-skipna-false"></a>`pandas.arrays.IntegerArray.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-argmax-skipna-true"></a>`pandas.arrays.IntegerArray.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-argmin"></a>

## [`pandas.arrays.IntegerArray.argmin`](../../objects/arrays/IntegerArray.md#arrays-integerarray-argmin)

- [ ] <a id="arrays-integerarray-argmin-skipna-false"></a>`pandas.arrays.IntegerArray.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-argmin-skipna-true"></a>`pandas.arrays.IntegerArray.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-argsort"></a>

## [`pandas.arrays.IntegerArray.argsort`](../../objects/arrays/IntegerArray.md#arrays-integerarray-argsort)

- [ ] <a id="arrays-integerarray-argsort-ascending-false"></a>`pandas.arrays.IntegerArray.argsort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-integerarray-argsort-ascending-true"></a>`pandas.arrays.IntegerArray.argsort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-integerarray-argsort-kind-heapsort"></a>`pandas.arrays.IntegerArray.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-integerarray-argsort-kind-mergesort"></a>`pandas.arrays.IntegerArray.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-integerarray-argsort-kind-quicksort"></a>`pandas.arrays.IntegerArray.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-integerarray-argsort-kind-stable"></a>`pandas.arrays.IntegerArray.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-integerarray-argsort-na-position-first"></a>`pandas.arrays.IntegerArray.argsort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-integerarray-argsort-na-position-last"></a>`pandas.arrays.IntegerArray.argsort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-integerarray-astype"></a>

## [`pandas.arrays.IntegerArray.astype`](../../objects/arrays/IntegerArray.md#arrays-integerarray-astype)

- [ ] <a id="arrays-integerarray-astype-copy-false"></a>`pandas.arrays.IntegerArray.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, declaration
- [ ] <a id="arrays-integerarray-astype-copy-true"></a>`pandas.arrays.IntegerArray.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, declaration

<a id="section-pandas-arrays-integerarray-duplicated"></a>

## [`pandas.arrays.IntegerArray.duplicated`](../../objects/arrays/IntegerArray.md#arrays-integerarray-duplicated)

- [ ] <a id="arrays-integerarray-duplicated-keep-first"></a>`pandas.arrays.IntegerArray.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-integerarray-duplicated-keep-last"></a>`pandas.arrays.IntegerArray.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-integerarray-duplicated-keep-false"></a>`pandas.arrays.IntegerArray.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-arrays-integerarray-factorize"></a>

## [`pandas.arrays.IntegerArray.factorize`](../../objects/arrays/IntegerArray.md#arrays-integerarray-factorize)

- [ ] <a id="arrays-integerarray-factorize-use-na-sentinel-false"></a>`pandas.arrays.IntegerArray.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="arrays-integerarray-factorize-use-na-sentinel-true"></a>`pandas.arrays.IntegerArray.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-arrays-integerarray-fillna"></a>

## [`pandas.arrays.IntegerArray.fillna`](../../objects/arrays/IntegerArray.md#arrays-integerarray-fillna)

- [ ] <a id="arrays-integerarray-fillna-copy-false"></a>`pandas.arrays.IntegerArray.fillna(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-integerarray-fillna-copy-true"></a>`pandas.arrays.IntegerArray.fillna(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-integerarray-interpolate"></a>

## [`pandas.arrays.IntegerArray.interpolate`](../../objects/arrays/IntegerArray.md#arrays-integerarray-interpolate)

- [ ] <a id="arrays-integerarray-interpolate-copy-false"></a>`pandas.arrays.IntegerArray.interpolate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-integerarray-interpolate-copy-true"></a>`pandas.arrays.IntegerArray.interpolate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-akima"></a>`pandas.arrays.IntegerArray.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-barycentric"></a>`pandas.arrays.IntegerArray.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-cubic"></a>`pandas.arrays.IntegerArray.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-cubicspline"></a>`pandas.arrays.IntegerArray.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-from-derivatives"></a>`pandas.arrays.IntegerArray.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-index"></a>`pandas.arrays.IntegerArray.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-krogh"></a>`pandas.arrays.IntegerArray.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-linear"></a>`pandas.arrays.IntegerArray.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-nearest"></a>`pandas.arrays.IntegerArray.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-pchip"></a>`pandas.arrays.IntegerArray.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-piecewise-polynomial"></a>`pandas.arrays.IntegerArray.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-polynomial"></a>`pandas.arrays.IntegerArray.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-quadratic"></a>`pandas.arrays.IntegerArray.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-slinear"></a>`pandas.arrays.IntegerArray.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-spline"></a>`pandas.arrays.IntegerArray.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-time"></a>`pandas.arrays.IntegerArray.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-values"></a>`pandas.arrays.IntegerArray.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-integerarray-interpolate-method-zero"></a>`pandas.arrays.IntegerArray.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-arrays-integerarray-kurt"></a>

## [`pandas.arrays.IntegerArray.kurt`](../../objects/arrays/IntegerArray.md#arrays-integerarray-kurt)

- [ ] <a id="arrays-integerarray-kurt-skipna-false"></a>`pandas.arrays.IntegerArray.kurt(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-kurt-skipna-true"></a>`pandas.arrays.IntegerArray.kurt(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-map"></a>

## [`pandas.arrays.IntegerArray.map`](../../objects/arrays/IntegerArray.md#arrays-integerarray-map)

- [ ] <a id="arrays-integerarray-map-na-action-ignore"></a>`pandas.arrays.IntegerArray.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="arrays-integerarray-map-na-action-none"></a>`pandas.arrays.IntegerArray.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-arrays-integerarray-max"></a>

## [`pandas.arrays.IntegerArray.max`](../../objects/arrays/IntegerArray.md#arrays-integerarray-max)

- [ ] <a id="arrays-integerarray-max-skipna-false"></a>`pandas.arrays.IntegerArray.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-max-skipna-true"></a>`pandas.arrays.IntegerArray.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-mean"></a>

## [`pandas.arrays.IntegerArray.mean`](../../objects/arrays/IntegerArray.md#arrays-integerarray-mean)

- [ ] <a id="arrays-integerarray-mean-skipna-false"></a>`pandas.arrays.IntegerArray.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-mean-skipna-true"></a>`pandas.arrays.IntegerArray.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-median"></a>

## [`pandas.arrays.IntegerArray.median`](../../objects/arrays/IntegerArray.md#arrays-integerarray-median)

- [ ] <a id="arrays-integerarray-median-skipna-false"></a>`pandas.arrays.IntegerArray.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-median-skipna-true"></a>`pandas.arrays.IntegerArray.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-min"></a>

## [`pandas.arrays.IntegerArray.min`](../../objects/arrays/IntegerArray.md#arrays-integerarray-min)

- [ ] <a id="arrays-integerarray-min-skipna-false"></a>`pandas.arrays.IntegerArray.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-min-skipna-true"></a>`pandas.arrays.IntegerArray.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-prod"></a>

## [`pandas.arrays.IntegerArray.prod`](../../objects/arrays/IntegerArray.md#arrays-integerarray-prod)

- [ ] <a id="arrays-integerarray-prod-skipna-false"></a>`pandas.arrays.IntegerArray.prod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-prod-skipna-true"></a>`pandas.arrays.IntegerArray.prod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-ravel"></a>

## [`pandas.arrays.IntegerArray.ravel`](../../objects/arrays/IntegerArray.md#arrays-integerarray-ravel)

- [ ] <a id="arrays-integerarray-ravel-order-a"></a>`pandas.arrays.IntegerArray.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="arrays-integerarray-ravel-order-c"></a>`pandas.arrays.IntegerArray.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="arrays-integerarray-ravel-order-f"></a>`pandas.arrays.IntegerArray.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="arrays-integerarray-ravel-order-k"></a>`pandas.arrays.IntegerArray.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="arrays-integerarray-ravel-order-none"></a>`pandas.arrays.IntegerArray.ravel(order=None)` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring

<a id="section-pandas-arrays-integerarray-searchsorted"></a>

## [`pandas.arrays.IntegerArray.searchsorted`](../../objects/arrays/IntegerArray.md#arrays-integerarray-searchsorted)

- [ ] <a id="arrays-integerarray-searchsorted-side-left"></a>`pandas.arrays.IntegerArray.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="arrays-integerarray-searchsorted-side-right"></a>`pandas.arrays.IntegerArray.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-arrays-integerarray-sem"></a>

## [`pandas.arrays.IntegerArray.sem`](../../objects/arrays/IntegerArray.md#arrays-integerarray-sem)

- [ ] <a id="arrays-integerarray-sem-skipna-false"></a>`pandas.arrays.IntegerArray.sem(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-sem-skipna-true"></a>`pandas.arrays.IntegerArray.sem(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-skew"></a>

## [`pandas.arrays.IntegerArray.skew`](../../objects/arrays/IntegerArray.md#arrays-integerarray-skew)

- [ ] <a id="arrays-integerarray-skew-skipna-false"></a>`pandas.arrays.IntegerArray.skew(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-skew-skipna-true"></a>`pandas.arrays.IntegerArray.skew(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-sort"></a>

## [`pandas.arrays.IntegerArray.sort`](../../objects/arrays/IntegerArray.md#arrays-integerarray-sort)

- [ ] <a id="arrays-integerarray-sort-ascending-false"></a>`pandas.arrays.IntegerArray.sort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-integerarray-sort-ascending-true"></a>`pandas.arrays.IntegerArray.sort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-integerarray-sort-kind-heapsort"></a>`pandas.arrays.IntegerArray.sort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-integerarray-sort-kind-mergesort"></a>`pandas.arrays.IntegerArray.sort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-integerarray-sort-kind-quicksort"></a>`pandas.arrays.IntegerArray.sort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-integerarray-sort-kind-stable"></a>`pandas.arrays.IntegerArray.sort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-integerarray-sort-na-position-first"></a>`pandas.arrays.IntegerArray.sort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-integerarray-sort-na-position-last"></a>`pandas.arrays.IntegerArray.sort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-integerarray-std"></a>

## [`pandas.arrays.IntegerArray.std`](../../objects/arrays/IntegerArray.md#arrays-integerarray-std)

- [ ] <a id="arrays-integerarray-std-skipna-false"></a>`pandas.arrays.IntegerArray.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-std-skipna-true"></a>`pandas.arrays.IntegerArray.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-sum"></a>

## [`pandas.arrays.IntegerArray.sum`](../../objects/arrays/IntegerArray.md#arrays-integerarray-sum)

- [ ] <a id="arrays-integerarray-sum-skipna-false"></a>`pandas.arrays.IntegerArray.sum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-sum-skipna-true"></a>`pandas.arrays.IntegerArray.sum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-integerarray-take"></a>

## [`pandas.arrays.IntegerArray.take`](../../objects/arrays/IntegerArray.md#arrays-integerarray-take)

- [ ] <a id="arrays-integerarray-take-allow-fill-false"></a>`pandas.arrays.IntegerArray.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-integerarray-take-allow-fill-true"></a>`pandas.arrays.IntegerArray.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-integerarray-take-fill-value-false"></a>`pandas.arrays.IntegerArray.take(fill_value=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-integerarray-take-fill-value-none"></a>`pandas.arrays.IntegerArray.take(fill_value=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-integerarray-take-fill-value-true"></a>`pandas.arrays.IntegerArray.take(fill_value=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-integerarray-to-numpy"></a>

## [`pandas.arrays.IntegerArray.to_numpy`](../../objects/arrays/IntegerArray.md#arrays-integerarray-to-numpy)

- [ ] <a id="arrays-integerarray-to-numpy-copy-false"></a>`pandas.arrays.IntegerArray.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-integerarray-to-numpy-copy-true"></a>`pandas.arrays.IntegerArray.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-integerarray-value-counts"></a>

## [`pandas.arrays.IntegerArray.value_counts`](../../objects/arrays/IntegerArray.md#arrays-integerarray-value-counts)

- [ ] <a id="arrays-integerarray-value-counts-dropna-false"></a>`pandas.arrays.IntegerArray.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="arrays-integerarray-value-counts-dropna-true"></a>`pandas.arrays.IntegerArray.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-arrays-integerarray-var"></a>

## [`pandas.arrays.IntegerArray.var`](../../objects/arrays/IntegerArray.md#arrays-integerarray-var)

- [ ] <a id="arrays-integerarray-var-skipna-false"></a>`pandas.arrays.IntegerArray.var(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-integerarray-var-skipna-true"></a>`pandas.arrays.IntegerArray.var(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-array"></a>

## [`pandas.arrays.IntervalArray.__array__`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-array)

- [ ] <a id="arrays-intervalarray-array-copy-false"></a>`pandas.arrays.IntervalArray.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-intervalarray-array-copy-none"></a>`pandas.arrays.IntervalArray.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-intervalarray-array-copy-true"></a>`pandas.arrays.IntervalArray.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-arrays-intervalarray-accumulate"></a>

## [`pandas.arrays.IntervalArray._accumulate`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-accumulate)

- [ ] <a id="arrays-intervalarray-accumulate-skipna-false"></a>`pandas.arrays.IntervalArray._accumulate(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-intervalarray-accumulate-skipna-true"></a>`pandas.arrays.IntervalArray._accumulate(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-formatter"></a>

## [`pandas.arrays.IntervalArray._formatter`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-formatter)

- [ ] <a id="arrays-intervalarray-formatter-boxed-false"></a>`pandas.arrays.IntervalArray._formatter(boxed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-intervalarray-formatter-boxed-true"></a>`pandas.arrays.IntervalArray._formatter(boxed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-from-sequence"></a>

## [`pandas.arrays.IntervalArray._from_sequence`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-from-sequence)

- [ ] <a id="arrays-intervalarray-from-sequence-copy-false"></a>`pandas.arrays.IntervalArray._from_sequence(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-intervalarray-from-sequence-copy-true"></a>`pandas.arrays.IntervalArray._from_sequence(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-from-sequence-of-strings"></a>

## [`pandas.arrays.IntervalArray._from_sequence_of_strings`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-from-sequence-of-strings)

- [ ] <a id="arrays-intervalarray-from-sequence-of-strings-copy-false"></a>`pandas.arrays.IntervalArray._from_sequence_of_strings(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-intervalarray-from-sequence-of-strings-copy-true"></a>`pandas.arrays.IntervalArray._from_sequence_of_strings(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-hash-pandas-object"></a>

## [`pandas.arrays.IntervalArray._hash_pandas_object`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-hash-pandas-object)

- [ ] <a id="arrays-intervalarray-hash-pandas-object-categorize-false"></a>`pandas.arrays.IntervalArray._hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-intervalarray-hash-pandas-object-categorize-true"></a>`pandas.arrays.IntervalArray._hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-intervalarray-pad-or-backfill"></a>

## [`pandas.arrays.IntervalArray._pad_or_backfill`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-pad-or-backfill)

- [ ] <a id="arrays-intervalarray-pad-or-backfill-copy-false"></a>`pandas.arrays.IntervalArray._pad_or_backfill(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-intervalarray-pad-or-backfill-copy-true"></a>`pandas.arrays.IntervalArray._pad_or_backfill(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-intervalarray-pad-or-backfill-limit-area-inside"></a>`pandas.arrays.IntervalArray._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-intervalarray-pad-or-backfill-limit-area-outside"></a>`pandas.arrays.IntervalArray._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-intervalarray-pad-or-backfill-limit-area-none"></a>`pandas.arrays.IntervalArray._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-intervalarray-pad-or-backfill-method-backfill"></a>`pandas.arrays.IntervalArray._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-intervalarray-pad-or-backfill-method-bfill"></a>`pandas.arrays.IntervalArray._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-intervalarray-pad-or-backfill-method-ffill"></a>`pandas.arrays.IntervalArray._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-intervalarray-pad-or-backfill-method-pad"></a>`pandas.arrays.IntervalArray._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-arrays-intervalarray-reduce"></a>

## [`pandas.arrays.IntervalArray._reduce`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-reduce-2)

- [ ] <a id="arrays-intervalarray-reduce-keepdims-false"></a>`pandas.arrays.IntervalArray._reduce(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-intervalarray-reduce-keepdims-true"></a>`pandas.arrays.IntervalArray._reduce(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-intervalarray-reduce-skipna-false"></a>`pandas.arrays.IntervalArray._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-intervalarray-reduce-skipna-true"></a>`pandas.arrays.IntervalArray._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-argmax"></a>

## [`pandas.arrays.IntervalArray.argmax`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-argmax)

- [ ] <a id="arrays-intervalarray-argmax-skipna-false"></a>`pandas.arrays.IntervalArray.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-intervalarray-argmax-skipna-true"></a>`pandas.arrays.IntervalArray.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-argmin"></a>

## [`pandas.arrays.IntervalArray.argmin`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-argmin)

- [ ] <a id="arrays-intervalarray-argmin-skipna-false"></a>`pandas.arrays.IntervalArray.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-intervalarray-argmin-skipna-true"></a>`pandas.arrays.IntervalArray.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-argsort"></a>

## [`pandas.arrays.IntervalArray.argsort`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-argsort)

- [ ] <a id="arrays-intervalarray-argsort-ascending-false"></a>`pandas.arrays.IntervalArray.argsort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-intervalarray-argsort-ascending-true"></a>`pandas.arrays.IntervalArray.argsort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-intervalarray-argsort-kind-heapsort"></a>`pandas.arrays.IntervalArray.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-intervalarray-argsort-kind-mergesort"></a>`pandas.arrays.IntervalArray.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-intervalarray-argsort-kind-quicksort"></a>`pandas.arrays.IntervalArray.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-intervalarray-argsort-kind-stable"></a>`pandas.arrays.IntervalArray.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-intervalarray-argsort-na-position-first"></a>`pandas.arrays.IntervalArray.argsort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-intervalarray-argsort-na-position-last"></a>`pandas.arrays.IntervalArray.argsort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-intervalarray-astype"></a>

## [`pandas.arrays.IntervalArray.astype`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-astype)

- [ ] <a id="arrays-intervalarray-astype-copy-false"></a>`pandas.arrays.IntervalArray.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-intervalarray-astype-copy-true"></a>`pandas.arrays.IntervalArray.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-duplicated"></a>

## [`pandas.arrays.IntervalArray.duplicated`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-duplicated)

- [ ] <a id="arrays-intervalarray-duplicated-keep-first"></a>`pandas.arrays.IntervalArray.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-intervalarray-duplicated-keep-last"></a>`pandas.arrays.IntervalArray.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-intervalarray-duplicated-keep-false"></a>`pandas.arrays.IntervalArray.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-arrays-intervalarray-factorize"></a>

## [`pandas.arrays.IntervalArray.factorize`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-factorize)

- [ ] <a id="arrays-intervalarray-factorize-use-na-sentinel-false"></a>`pandas.arrays.IntervalArray.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="arrays-intervalarray-factorize-use-na-sentinel-true"></a>`pandas.arrays.IntervalArray.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-fillna"></a>

## [`pandas.arrays.IntervalArray.fillna`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-fillna)

- [ ] <a id="arrays-intervalarray-fillna-copy-false"></a>`pandas.arrays.IntervalArray.fillna(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-intervalarray-fillna-copy-true"></a>`pandas.arrays.IntervalArray.fillna(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-from-arrays"></a>

## [`pandas.arrays.IntervalArray.from_arrays`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-from-arrays)

- [ ] <a id="arrays-intervalarray-from-arrays-closed-both"></a>`pandas.arrays.IntervalArray.from_arrays(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-from-arrays-closed-left"></a>`pandas.arrays.IntervalArray.from_arrays(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-from-arrays-closed-neither"></a>`pandas.arrays.IntervalArray.from_arrays(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-from-arrays-closed-right"></a>`pandas.arrays.IntervalArray.from_arrays(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-from-arrays-copy-false"></a>`pandas.arrays.IntervalArray.from_arrays(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-intervalarray-from-arrays-copy-true"></a>`pandas.arrays.IntervalArray.from_arrays(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-arrays-intervalarray-from-breaks"></a>

## [`pandas.arrays.IntervalArray.from_breaks`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-from-breaks)

- [ ] <a id="arrays-intervalarray-from-breaks-closed-both"></a>`pandas.arrays.IntervalArray.from_breaks(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-from-breaks-closed-left"></a>`pandas.arrays.IntervalArray.from_breaks(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-from-breaks-closed-neither"></a>`pandas.arrays.IntervalArray.from_breaks(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-from-breaks-closed-right"></a>`pandas.arrays.IntervalArray.from_breaks(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-from-breaks-copy-false"></a>`pandas.arrays.IntervalArray.from_breaks(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-intervalarray-from-breaks-copy-true"></a>`pandas.arrays.IntervalArray.from_breaks(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-arrays-intervalarray-from-tuples"></a>

## [`pandas.arrays.IntervalArray.from_tuples`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-from-tuples)

- [ ] <a id="arrays-intervalarray-from-tuples-closed-both"></a>`pandas.arrays.IntervalArray.from_tuples(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-from-tuples-closed-left"></a>`pandas.arrays.IntervalArray.from_tuples(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-from-tuples-closed-neither"></a>`pandas.arrays.IntervalArray.from_tuples(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-from-tuples-closed-right"></a>`pandas.arrays.IntervalArray.from_tuples(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-from-tuples-copy-false"></a>`pandas.arrays.IntervalArray.from_tuples(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="arrays-intervalarray-from-tuples-copy-true"></a>`pandas.arrays.IntervalArray.from_tuples(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-arrays-intervalarray-interpolate"></a>

## [`pandas.arrays.IntervalArray.interpolate`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-interpolate)

- [ ] <a id="arrays-intervalarray-interpolate-copy-false"></a>`pandas.arrays.IntervalArray.interpolate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-intervalarray-interpolate-copy-true"></a>`pandas.arrays.IntervalArray.interpolate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-intervalarray-interpolate-limit-area-inside"></a>`pandas.arrays.IntervalArray.interpolate(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-intervalarray-interpolate-limit-area-outside"></a>`pandas.arrays.IntervalArray.interpolate(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-intervalarray-interpolate-limit-direction-backward"></a>`pandas.arrays.IntervalArray.interpolate(limit_direction='backward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-intervalarray-interpolate-limit-direction-both"></a>`pandas.arrays.IntervalArray.interpolate(limit_direction='both')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-intervalarray-interpolate-limit-direction-forward"></a>`pandas.arrays.IntervalArray.interpolate(limit_direction='forward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-intervalarray-interpolate-method-akima"></a>`pandas.arrays.IntervalArray.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-barycentric"></a>`pandas.arrays.IntervalArray.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-cubic"></a>`pandas.arrays.IntervalArray.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-cubicspline"></a>`pandas.arrays.IntervalArray.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-from-derivatives"></a>`pandas.arrays.IntervalArray.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-index"></a>`pandas.arrays.IntervalArray.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-krogh"></a>`pandas.arrays.IntervalArray.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-linear"></a>`pandas.arrays.IntervalArray.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-nearest"></a>`pandas.arrays.IntervalArray.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-pchip"></a>`pandas.arrays.IntervalArray.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-piecewise-polynomial"></a>`pandas.arrays.IntervalArray.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-polynomial"></a>`pandas.arrays.IntervalArray.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-quadratic"></a>`pandas.arrays.IntervalArray.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-slinear"></a>`pandas.arrays.IntervalArray.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-spline"></a>`pandas.arrays.IntervalArray.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-time"></a>`pandas.arrays.IntervalArray.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-values"></a>`pandas.arrays.IntervalArray.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-intervalarray-interpolate-method-zero"></a>`pandas.arrays.IntervalArray.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-arrays-intervalarray-map"></a>

## [`pandas.arrays.IntervalArray.map`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-map)

- [ ] <a id="arrays-intervalarray-map-na-action-ignore"></a>`pandas.arrays.IntervalArray.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="arrays-intervalarray-map-na-action-none"></a>`pandas.arrays.IntervalArray.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-arrays-intervalarray-max"></a>

## [`pandas.arrays.IntervalArray.max`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-max)

- [ ] <a id="arrays-intervalarray-max-skipna-false"></a>`pandas.arrays.IntervalArray.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-intervalarray-max-skipna-true"></a>`pandas.arrays.IntervalArray.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-min"></a>

## [`pandas.arrays.IntervalArray.min`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-min)

- [ ] <a id="arrays-intervalarray-min-skipna-false"></a>`pandas.arrays.IntervalArray.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-intervalarray-min-skipna-true"></a>`pandas.arrays.IntervalArray.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-ravel"></a>

## [`pandas.arrays.IntervalArray.ravel`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-ravel)

- [ ] <a id="arrays-intervalarray-ravel-order-a"></a>`pandas.arrays.IntervalArray.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-intervalarray-ravel-order-c"></a>`pandas.arrays.IntervalArray.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-intervalarray-ravel-order-f"></a>`pandas.arrays.IntervalArray.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-intervalarray-ravel-order-k"></a>`pandas.arrays.IntervalArray.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-intervalarray-ravel-order-none"></a>`pandas.arrays.IntervalArray.ravel(order=None)` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring

<a id="section-pandas-arrays-intervalarray-searchsorted"></a>

## [`pandas.arrays.IntervalArray.searchsorted`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-searchsorted)

- [ ] <a id="arrays-intervalarray-searchsorted-side-left"></a>`pandas.arrays.IntervalArray.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="arrays-intervalarray-searchsorted-side-right"></a>`pandas.arrays.IntervalArray.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-arrays-intervalarray-set-closed"></a>

## [`pandas.arrays.IntervalArray.set_closed`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-set-closed)

- [ ] <a id="arrays-intervalarray-set-closed-closed-both"></a>`pandas.arrays.IntervalArray.set_closed(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-set-closed-closed-left"></a>`pandas.arrays.IntervalArray.set_closed(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-set-closed-closed-neither"></a>`pandas.arrays.IntervalArray.set_closed(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="arrays-intervalarray-set-closed-closed-right"></a>`pandas.arrays.IntervalArray.set_closed(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual

<a id="section-pandas-arrays-intervalarray-sort"></a>

## [`pandas.arrays.IntervalArray.sort`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-sort)

- [ ] <a id="arrays-intervalarray-sort-ascending-false"></a>`pandas.arrays.IntervalArray.sort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-intervalarray-sort-ascending-true"></a>`pandas.arrays.IntervalArray.sort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-intervalarray-sort-kind-heapsort"></a>`pandas.arrays.IntervalArray.sort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-intervalarray-sort-kind-mergesort"></a>`pandas.arrays.IntervalArray.sort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-intervalarray-sort-kind-quicksort"></a>`pandas.arrays.IntervalArray.sort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-intervalarray-sort-kind-stable"></a>`pandas.arrays.IntervalArray.sort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-intervalarray-sort-na-position-first"></a>`pandas.arrays.IntervalArray.sort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-intervalarray-sort-na-position-last"></a>`pandas.arrays.IntervalArray.sort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-intervalarray-take"></a>

## [`pandas.arrays.IntervalArray.take`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-take)

- [ ] <a id="arrays-intervalarray-take-allow-fill-false"></a>`pandas.arrays.IntervalArray.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-intervalarray-take-allow-fill-true"></a>`pandas.arrays.IntervalArray.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-to-numpy"></a>

## [`pandas.arrays.IntervalArray.to_numpy`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-to-numpy)

- [ ] <a id="arrays-intervalarray-to-numpy-copy-false"></a>`pandas.arrays.IntervalArray.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-intervalarray-to-numpy-copy-true"></a>`pandas.arrays.IntervalArray.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-intervalarray-to-tuples"></a>

## [`pandas.arrays.IntervalArray.to_tuples`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-to-tuples)

- [ ] <a id="arrays-intervalarray-to-tuples-na-tuple-false"></a>`pandas.arrays.IntervalArray.to_tuples(na_tuple=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="arrays-intervalarray-to-tuples-na-tuple-true"></a>`pandas.arrays.IntervalArray.to_tuples(na_tuple=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-arrays-intervalarray-value-counts"></a>

## [`pandas.arrays.IntervalArray.value_counts`](../../objects/arrays/IntervalArray.md#arrays-intervalarray-value-counts)

- [ ] <a id="arrays-intervalarray-value-counts-dropna-false"></a>`pandas.arrays.IntervalArray.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="arrays-intervalarray-value-counts-dropna-true"></a>`pandas.arrays.IntervalArray.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-arrays-periodarray-array"></a>

## [`pandas.arrays.PeriodArray.__array__`](../../objects/arrays/PeriodArray.md#arrays-periodarray-array)

- [ ] <a id="arrays-periodarray-array-copy-false"></a>`pandas.arrays.PeriodArray.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-periodarray-array-copy-none"></a>`pandas.arrays.PeriodArray.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-periodarray-array-copy-true"></a>`pandas.arrays.PeriodArray.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-arrays-periodarray-accumulate"></a>

## [`pandas.arrays.PeriodArray._accumulate`](../../objects/arrays/PeriodArray.md#arrays-periodarray-accumulate)

- [ ] <a id="arrays-periodarray-accumulate-skipna-false"></a>`pandas.arrays.PeriodArray._accumulate(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-periodarray-accumulate-skipna-true"></a>`pandas.arrays.PeriodArray._accumulate(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-periodarray-formatter"></a>

## [`pandas.arrays.PeriodArray._formatter`](../../objects/arrays/PeriodArray.md#arrays-periodarray-formatter)

- [ ] <a id="arrays-periodarray-formatter-boxed-false"></a>`pandas.arrays.PeriodArray._formatter(boxed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-periodarray-formatter-boxed-true"></a>`pandas.arrays.PeriodArray._formatter(boxed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-arrays-periodarray-from-sequence"></a>

## [`pandas.arrays.PeriodArray._from_sequence`](../../objects/arrays/PeriodArray.md#arrays-periodarray-from-sequence)

- [ ] <a id="arrays-periodarray-from-sequence-copy-false"></a>`pandas.arrays.PeriodArray._from_sequence(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-periodarray-from-sequence-copy-true"></a>`pandas.arrays.PeriodArray._from_sequence(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-periodarray-from-sequence-of-strings"></a>

## [`pandas.arrays.PeriodArray._from_sequence_of_strings`](../../objects/arrays/PeriodArray.md#arrays-periodarray-from-sequence-of-strings)

- [ ] <a id="arrays-periodarray-from-sequence-of-strings-copy-false"></a>`pandas.arrays.PeriodArray._from_sequence_of_strings(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-periodarray-from-sequence-of-strings-copy-true"></a>`pandas.arrays.PeriodArray._from_sequence_of_strings(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-periodarray-hash-pandas-object"></a>

## [`pandas.arrays.PeriodArray._hash_pandas_object`](../../objects/arrays/PeriodArray.md#arrays-periodarray-hash-pandas-object)

- [ ] <a id="arrays-periodarray-hash-pandas-object-categorize-false"></a>`pandas.arrays.PeriodArray._hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-periodarray-hash-pandas-object-categorize-true"></a>`pandas.arrays.PeriodArray._hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-periodarray-pad-or-backfill"></a>

## [`pandas.arrays.PeriodArray._pad_or_backfill`](../../objects/arrays/PeriodArray.md#arrays-periodarray-pad-or-backfill)

- [ ] <a id="arrays-periodarray-pad-or-backfill-copy-false"></a>`pandas.arrays.PeriodArray._pad_or_backfill(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-periodarray-pad-or-backfill-copy-true"></a>`pandas.arrays.PeriodArray._pad_or_backfill(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-periodarray-pad-or-backfill-limit-area-inside"></a>`pandas.arrays.PeriodArray._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-periodarray-pad-or-backfill-limit-area-outside"></a>`pandas.arrays.PeriodArray._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-periodarray-pad-or-backfill-limit-area-none"></a>`pandas.arrays.PeriodArray._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-periodarray-pad-or-backfill-method-backfill"></a>`pandas.arrays.PeriodArray._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-periodarray-pad-or-backfill-method-bfill"></a>`pandas.arrays.PeriodArray._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-periodarray-pad-or-backfill-method-ffill"></a>`pandas.arrays.PeriodArray._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-periodarray-pad-or-backfill-method-pad"></a>`pandas.arrays.PeriodArray._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-arrays-periodarray-reduce"></a>

## [`pandas.arrays.PeriodArray._reduce`](../../objects/arrays/PeriodArray.md#arrays-periodarray-reduce-2)

- [ ] <a id="arrays-periodarray-reduce-keepdims-false"></a>`pandas.arrays.PeriodArray._reduce(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-periodarray-reduce-keepdims-true"></a>`pandas.arrays.PeriodArray._reduce(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-periodarray-reduce-skipna-false"></a>`pandas.arrays.PeriodArray._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-periodarray-reduce-skipna-true"></a>`pandas.arrays.PeriodArray._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-periodarray-argmax"></a>

## [`pandas.arrays.PeriodArray.argmax`](../../objects/arrays/PeriodArray.md#arrays-periodarray-argmax)

- [ ] <a id="arrays-periodarray-argmax-skipna-false"></a>`pandas.arrays.PeriodArray.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-periodarray-argmax-skipna-true"></a>`pandas.arrays.PeriodArray.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-periodarray-argmin"></a>

## [`pandas.arrays.PeriodArray.argmin`](../../objects/arrays/PeriodArray.md#arrays-periodarray-argmin)

- [ ] <a id="arrays-periodarray-argmin-skipna-false"></a>`pandas.arrays.PeriodArray.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-periodarray-argmin-skipna-true"></a>`pandas.arrays.PeriodArray.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-periodarray-argsort"></a>

## [`pandas.arrays.PeriodArray.argsort`](../../objects/arrays/PeriodArray.md#arrays-periodarray-argsort)

- [ ] <a id="arrays-periodarray-argsort-ascending-false"></a>`pandas.arrays.PeriodArray.argsort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-periodarray-argsort-ascending-true"></a>`pandas.arrays.PeriodArray.argsort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-periodarray-argsort-kind-heapsort"></a>`pandas.arrays.PeriodArray.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-periodarray-argsort-kind-mergesort"></a>`pandas.arrays.PeriodArray.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-periodarray-argsort-kind-quicksort"></a>`pandas.arrays.PeriodArray.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-periodarray-argsort-kind-stable"></a>`pandas.arrays.PeriodArray.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-periodarray-argsort-na-position-first"></a>`pandas.arrays.PeriodArray.argsort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-periodarray-argsort-na-position-last"></a>`pandas.arrays.PeriodArray.argsort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-periodarray-asfreq"></a>

## [`pandas.arrays.PeriodArray.asfreq`](../../objects/arrays/PeriodArray.md#arrays-periodarray-asfreq)

- [ ] <a id="arrays-periodarray-asfreq-how-e"></a>`pandas.arrays.PeriodArray.asfreq(how='e')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring
- [ ] <a id="arrays-periodarray-asfreq-how-end"></a>`pandas.arrays.PeriodArray.asfreq(how='end')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring
- [ ] <a id="arrays-periodarray-asfreq-how-s"></a>`pandas.arrays.PeriodArray.asfreq(how='s')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring
- [ ] <a id="arrays-periodarray-asfreq-how-start"></a>`pandas.arrays.PeriodArray.asfreq(how='start')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring

<a id="section-pandas-arrays-periodarray-astype"></a>

## [`pandas.arrays.PeriodArray.astype`](../../objects/arrays/PeriodArray.md#arrays-periodarray-astype)

- [ ] <a id="arrays-periodarray-astype-copy-false"></a>`pandas.arrays.PeriodArray.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-periodarray-astype-copy-true"></a>`pandas.arrays.PeriodArray.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-periodarray-duplicated"></a>

## [`pandas.arrays.PeriodArray.duplicated`](../../objects/arrays/PeriodArray.md#arrays-periodarray-duplicated)

- [ ] <a id="arrays-periodarray-duplicated-keep-first"></a>`pandas.arrays.PeriodArray.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-periodarray-duplicated-keep-last"></a>`pandas.arrays.PeriodArray.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-periodarray-duplicated-keep-false"></a>`pandas.arrays.PeriodArray.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-arrays-periodarray-factorize"></a>

## [`pandas.arrays.PeriodArray.factorize`](../../objects/arrays/PeriodArray.md#arrays-periodarray-factorize)

- [ ] <a id="arrays-periodarray-factorize-use-na-sentinel-false"></a>`pandas.arrays.PeriodArray.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="arrays-periodarray-factorize-use-na-sentinel-true"></a>`pandas.arrays.PeriodArray.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-arrays-periodarray-fillna"></a>

## [`pandas.arrays.PeriodArray.fillna`](../../objects/arrays/PeriodArray.md#arrays-periodarray-fillna)

- [ ] <a id="arrays-periodarray-fillna-copy-false"></a>`pandas.arrays.PeriodArray.fillna(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-periodarray-fillna-copy-true"></a>`pandas.arrays.PeriodArray.fillna(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-periodarray-interpolate"></a>

## [`pandas.arrays.PeriodArray.interpolate`](../../objects/arrays/PeriodArray.md#arrays-periodarray-interpolate)

- [ ] <a id="arrays-periodarray-interpolate-copy-false"></a>`pandas.arrays.PeriodArray.interpolate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-periodarray-interpolate-copy-true"></a>`pandas.arrays.PeriodArray.interpolate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-periodarray-interpolate-limit-area-inside"></a>`pandas.arrays.PeriodArray.interpolate(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-periodarray-interpolate-limit-area-outside"></a>`pandas.arrays.PeriodArray.interpolate(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-periodarray-interpolate-limit-direction-backward"></a>`pandas.arrays.PeriodArray.interpolate(limit_direction='backward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-periodarray-interpolate-limit-direction-both"></a>`pandas.arrays.PeriodArray.interpolate(limit_direction='both')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-periodarray-interpolate-limit-direction-forward"></a>`pandas.arrays.PeriodArray.interpolate(limit_direction='forward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-periodarray-interpolate-method-akima"></a>`pandas.arrays.PeriodArray.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-barycentric"></a>`pandas.arrays.PeriodArray.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-cubic"></a>`pandas.arrays.PeriodArray.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-cubicspline"></a>`pandas.arrays.PeriodArray.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-from-derivatives"></a>`pandas.arrays.PeriodArray.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-index"></a>`pandas.arrays.PeriodArray.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-krogh"></a>`pandas.arrays.PeriodArray.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-linear"></a>`pandas.arrays.PeriodArray.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-nearest"></a>`pandas.arrays.PeriodArray.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-pchip"></a>`pandas.arrays.PeriodArray.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-piecewise-polynomial"></a>`pandas.arrays.PeriodArray.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-polynomial"></a>`pandas.arrays.PeriodArray.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-quadratic"></a>`pandas.arrays.PeriodArray.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-slinear"></a>`pandas.arrays.PeriodArray.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-spline"></a>`pandas.arrays.PeriodArray.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-time"></a>`pandas.arrays.PeriodArray.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-values"></a>`pandas.arrays.PeriodArray.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-periodarray-interpolate-method-zero"></a>`pandas.arrays.PeriodArray.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-arrays-periodarray-map"></a>

## [`pandas.arrays.PeriodArray.map`](../../objects/arrays/PeriodArray.md#arrays-periodarray-map)

- [ ] <a id="arrays-periodarray-map-na-action-ignore"></a>`pandas.arrays.PeriodArray.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="arrays-periodarray-map-na-action-none"></a>`pandas.arrays.PeriodArray.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-arrays-periodarray-max"></a>

## [`pandas.arrays.PeriodArray.max`](../../objects/arrays/PeriodArray.md#arrays-periodarray-max)

- [ ] <a id="arrays-periodarray-max-skipna-false"></a>`pandas.arrays.PeriodArray.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-periodarray-max-skipna-true"></a>`pandas.arrays.PeriodArray.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-periodarray-mean"></a>

## [`pandas.arrays.PeriodArray.mean`](../../objects/arrays/PeriodArray.md#arrays-periodarray-mean)

- [ ] <a id="arrays-periodarray-mean-skipna-false"></a>`pandas.arrays.PeriodArray.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-periodarray-mean-skipna-true"></a>`pandas.arrays.PeriodArray.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-periodarray-median"></a>

## [`pandas.arrays.PeriodArray.median`](../../objects/arrays/PeriodArray.md#arrays-periodarray-median)

- [ ] <a id="arrays-periodarray-median-skipna-false"></a>`pandas.arrays.PeriodArray.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-periodarray-median-skipna-true"></a>`pandas.arrays.PeriodArray.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-periodarray-min"></a>

## [`pandas.arrays.PeriodArray.min`](../../objects/arrays/PeriodArray.md#arrays-periodarray-min)

- [ ] <a id="arrays-periodarray-min-skipna-false"></a>`pandas.arrays.PeriodArray.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-periodarray-min-skipna-true"></a>`pandas.arrays.PeriodArray.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-periodarray-searchsorted"></a>

## [`pandas.arrays.PeriodArray.searchsorted`](../../objects/arrays/PeriodArray.md#arrays-periodarray-searchsorted)

- [ ] <a id="arrays-periodarray-searchsorted-side-left"></a>`pandas.arrays.PeriodArray.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="arrays-periodarray-searchsorted-side-right"></a>`pandas.arrays.PeriodArray.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-arrays-periodarray-sort"></a>

## [`pandas.arrays.PeriodArray.sort`](../../objects/arrays/PeriodArray.md#arrays-periodarray-sort)

- [ ] <a id="arrays-periodarray-sort-ascending-false"></a>`pandas.arrays.PeriodArray.sort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-periodarray-sort-ascending-true"></a>`pandas.arrays.PeriodArray.sort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-periodarray-sort-kind-heapsort"></a>`pandas.arrays.PeriodArray.sort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-periodarray-sort-kind-mergesort"></a>`pandas.arrays.PeriodArray.sort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-periodarray-sort-kind-quicksort"></a>`pandas.arrays.PeriodArray.sort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-periodarray-sort-kind-stable"></a>`pandas.arrays.PeriodArray.sort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-periodarray-sort-na-position-first"></a>`pandas.arrays.PeriodArray.sort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-periodarray-sort-na-position-last"></a>`pandas.arrays.PeriodArray.sort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-periodarray-take"></a>

## [`pandas.arrays.PeriodArray.take`](../../objects/arrays/PeriodArray.md#arrays-periodarray-take)

- [ ] <a id="arrays-periodarray-take-allow-fill-false"></a>`pandas.arrays.PeriodArray.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-periodarray-take-allow-fill-true"></a>`pandas.arrays.PeriodArray.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default

<a id="section-pandas-arrays-periodarray-to-numpy"></a>

## [`pandas.arrays.PeriodArray.to_numpy`](../../objects/arrays/PeriodArray.md#arrays-periodarray-to-numpy)

- [ ] <a id="arrays-periodarray-to-numpy-copy-false"></a>`pandas.arrays.PeriodArray.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-periodarray-to-numpy-copy-true"></a>`pandas.arrays.PeriodArray.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-periodarray-to-timestamp"></a>

## [`pandas.arrays.PeriodArray.to_timestamp`](../../objects/arrays/PeriodArray.md#arrays-periodarray-to-timestamp)

- [ ] <a id="arrays-periodarray-to-timestamp-how-e"></a>`pandas.arrays.PeriodArray.to_timestamp(how='e')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring
- [ ] <a id="arrays-periodarray-to-timestamp-how-end"></a>`pandas.arrays.PeriodArray.to_timestamp(how='end')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring
- [ ] <a id="arrays-periodarray-to-timestamp-how-s"></a>`pandas.arrays.PeriodArray.to_timestamp(how='s')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring
- [ ] <a id="arrays-periodarray-to-timestamp-how-start"></a>`pandas.arrays.PeriodArray.to_timestamp(how='start')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring

<a id="section-pandas-arrays-periodarray-value-counts"></a>

## [`pandas.arrays.PeriodArray.value_counts`](../../objects/arrays/PeriodArray.md#arrays-periodarray-value-counts)

- [ ] <a id="arrays-periodarray-value-counts-dropna-false"></a>`pandas.arrays.PeriodArray.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="arrays-periodarray-value-counts-dropna-true"></a>`pandas.arrays.PeriodArray.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-arrays-periodarray-view"></a>

## [`pandas.arrays.PeriodArray.view`](../../objects/arrays/PeriodArray.md#arrays-periodarray-view)

- [ ] <a id="arrays-periodarray-view-dtype-m8-ns"></a>`pandas.arrays.PeriodArray.view(dtype='M8[ns]')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. declaration
- [ ] <a id="arrays-periodarray-view-dtype-m8-ns-2"></a>`pandas.arrays.PeriodArray.view(dtype='m8[ns]')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. declaration
- [ ] <a id="arrays-periodarray-view-dtype-none"></a>`pandas.arrays.PeriodArray.view(dtype=None)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation

<a id="section-pandas-arrays-sparsearray-array"></a>

## [`pandas.arrays.SparseArray.__array__`](../../objects/arrays/SparseArray.md#arrays-sparsearray-array)

- [ ] <a id="arrays-sparsearray-array-copy-false"></a>`pandas.arrays.SparseArray.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-sparsearray-array-copy-none"></a>`pandas.arrays.SparseArray.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-sparsearray-array-copy-true"></a>`pandas.arrays.SparseArray.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-arrays-sparsearray-accumulate"></a>

## [`pandas.arrays.SparseArray._accumulate`](../../objects/arrays/SparseArray.md#arrays-sparsearray-accumulate)

- [ ] <a id="arrays-sparsearray-accumulate-skipna-false"></a>`pandas.arrays.SparseArray._accumulate(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-accumulate-skipna-true"></a>`pandas.arrays.SparseArray._accumulate(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-formatter"></a>

## [`pandas.arrays.SparseArray._formatter`](../../objects/arrays/SparseArray.md#arrays-sparsearray-formatter)

- [ ] <a id="arrays-sparsearray-formatter-boxed-false"></a>`pandas.arrays.SparseArray._formatter(boxed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-sparsearray-formatter-boxed-true"></a>`pandas.arrays.SparseArray._formatter(boxed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-from-sequence"></a>

## [`pandas.arrays.SparseArray._from_sequence`](../../objects/arrays/SparseArray.md#arrays-sparsearray-from-sequence)

- [ ] <a id="arrays-sparsearray-from-sequence-copy-false"></a>`pandas.arrays.SparseArray._from_sequence(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-sparsearray-from-sequence-copy-true"></a>`pandas.arrays.SparseArray._from_sequence(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-from-sequence-of-strings"></a>

## [`pandas.arrays.SparseArray._from_sequence_of_strings`](../../objects/arrays/SparseArray.md#arrays-sparsearray-from-sequence-of-strings)

- [ ] <a id="arrays-sparsearray-from-sequence-of-strings-copy-false"></a>`pandas.arrays.SparseArray._from_sequence_of_strings(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-sparsearray-from-sequence-of-strings-copy-true"></a>`pandas.arrays.SparseArray._from_sequence_of_strings(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-hash-pandas-object"></a>

## [`pandas.arrays.SparseArray._hash_pandas_object`](../../objects/arrays/SparseArray.md#arrays-sparsearray-hash-pandas-object)

- [ ] <a id="arrays-sparsearray-hash-pandas-object-categorize-false"></a>`pandas.arrays.SparseArray._hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-sparsearray-hash-pandas-object-categorize-true"></a>`pandas.arrays.SparseArray._hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-sparsearray-pad-or-backfill"></a>

## [`pandas.arrays.SparseArray._pad_or_backfill`](../../objects/arrays/SparseArray.md#arrays-sparsearray-pad-or-backfill)

- [ ] <a id="arrays-sparsearray-pad-or-backfill-copy-false"></a>`pandas.arrays.SparseArray._pad_or_backfill(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-sparsearray-pad-or-backfill-copy-true"></a>`pandas.arrays.SparseArray._pad_or_backfill(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-sparsearray-pad-or-backfill-limit-area-inside"></a>`pandas.arrays.SparseArray._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-sparsearray-pad-or-backfill-limit-area-outside"></a>`pandas.arrays.SparseArray._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-sparsearray-pad-or-backfill-limit-area-none"></a>`pandas.arrays.SparseArray._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-sparsearray-pad-or-backfill-method-backfill"></a>`pandas.arrays.SparseArray._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-sparsearray-pad-or-backfill-method-bfill"></a>`pandas.arrays.SparseArray._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-sparsearray-pad-or-backfill-method-ffill"></a>`pandas.arrays.SparseArray._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-sparsearray-pad-or-backfill-method-pad"></a>`pandas.arrays.SparseArray._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-arrays-sparsearray-reduce"></a>

## [`pandas.arrays.SparseArray._reduce`](../../objects/arrays/SparseArray.md#arrays-sparsearray-reduce)

- [ ] <a id="arrays-sparsearray-reduce-keepdims-false"></a>`pandas.arrays.SparseArray._reduce(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-sparsearray-reduce-keepdims-true"></a>`pandas.arrays.SparseArray._reduce(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-sparsearray-reduce-skipna-false"></a>`pandas.arrays.SparseArray._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-reduce-skipna-true"></a>`pandas.arrays.SparseArray._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-all"></a>

## [`pandas.arrays.SparseArray.all`](../../objects/arrays/SparseArray.md#arrays-sparsearray-all)

- [ ] <a id="arrays-sparsearray-all-skipna-false"></a>`pandas.arrays.SparseArray.all(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-all-skipna-true"></a>`pandas.arrays.SparseArray.all(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-any"></a>

## [`pandas.arrays.SparseArray.any`](../../objects/arrays/SparseArray.md#arrays-sparsearray-any)

- [ ] <a id="arrays-sparsearray-any-skipna-false"></a>`pandas.arrays.SparseArray.any(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-any-skipna-true"></a>`pandas.arrays.SparseArray.any(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-argmax"></a>

## [`pandas.arrays.SparseArray.argmax`](../../objects/arrays/SparseArray.md#arrays-sparsearray-argmax)

- [ ] <a id="arrays-sparsearray-argmax-skipna-false"></a>`pandas.arrays.SparseArray.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-argmax-skipna-true"></a>`pandas.arrays.SparseArray.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-argmin"></a>

## [`pandas.arrays.SparseArray.argmin`](../../objects/arrays/SparseArray.md#arrays-sparsearray-argmin)

- [ ] <a id="arrays-sparsearray-argmin-skipna-false"></a>`pandas.arrays.SparseArray.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-argmin-skipna-true"></a>`pandas.arrays.SparseArray.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-argsort"></a>

## [`pandas.arrays.SparseArray.argsort`](../../objects/arrays/SparseArray.md#arrays-sparsearray-argsort)

- [ ] <a id="arrays-sparsearray-argsort-ascending-false"></a>`pandas.arrays.SparseArray.argsort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-sparsearray-argsort-ascending-true"></a>`pandas.arrays.SparseArray.argsort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-sparsearray-argsort-kind-heapsort"></a>`pandas.arrays.SparseArray.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-sparsearray-argsort-kind-mergesort"></a>`pandas.arrays.SparseArray.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-sparsearray-argsort-kind-quicksort"></a>`pandas.arrays.SparseArray.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-sparsearray-argsort-kind-stable"></a>`pandas.arrays.SparseArray.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-sparsearray-argsort-na-position-first"></a>`pandas.arrays.SparseArray.argsort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-sparsearray-argsort-na-position-last"></a>`pandas.arrays.SparseArray.argsort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-sparsearray-astype"></a>

## [`pandas.arrays.SparseArray.astype`](../../objects/arrays/SparseArray.md#arrays-sparsearray-astype)

- [ ] <a id="arrays-sparsearray-astype-copy-false"></a>`pandas.arrays.SparseArray.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-sparsearray-astype-copy-true"></a>`pandas.arrays.SparseArray.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-duplicated"></a>

## [`pandas.arrays.SparseArray.duplicated`](../../objects/arrays/SparseArray.md#arrays-sparsearray-duplicated)

- [ ] <a id="arrays-sparsearray-duplicated-keep-first"></a>`pandas.arrays.SparseArray.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-sparsearray-duplicated-keep-last"></a>`pandas.arrays.SparseArray.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-sparsearray-duplicated-keep-false"></a>`pandas.arrays.SparseArray.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-arrays-sparsearray-factorize"></a>

## [`pandas.arrays.SparseArray.factorize`](../../objects/arrays/SparseArray.md#arrays-sparsearray-factorize)

- [ ] <a id="arrays-sparsearray-factorize-use-na-sentinel-false"></a>`pandas.arrays.SparseArray.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="arrays-sparsearray-factorize-use-na-sentinel-true"></a>`pandas.arrays.SparseArray.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-fillna"></a>

## [`pandas.arrays.SparseArray.fillna`](../../objects/arrays/SparseArray.md#arrays-sparsearray-fillna)

- [ ] <a id="arrays-sparsearray-fillna-copy-false"></a>`pandas.arrays.SparseArray.fillna(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-sparsearray-fillna-copy-true"></a>`pandas.arrays.SparseArray.fillna(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-from-indices"></a>

## [`pandas.arrays.SparseArray.from_indices`](../../objects/arrays/SparseArray.md#arrays-sparsearray-from-indices)

- [ ] <a id="arrays-sparsearray-from-indices-kind-block"></a>`pandas.arrays.SparseArray.from_indices(kind='block')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. docstring
- [ ] <a id="arrays-sparsearray-from-indices-kind-integer"></a>`pandas.arrays.SparseArray.from_indices(kind='integer')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. docstring

<a id="section-pandas-arrays-sparsearray-interpolate"></a>

## [`pandas.arrays.SparseArray.interpolate`](../../objects/arrays/SparseArray.md#arrays-sparsearray-interpolate)

- [ ] <a id="arrays-sparsearray-interpolate-copy-false"></a>`pandas.arrays.SparseArray.interpolate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-sparsearray-interpolate-copy-true"></a>`pandas.arrays.SparseArray.interpolate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-sparsearray-interpolate-limit-area-inside"></a>`pandas.arrays.SparseArray.interpolate(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-sparsearray-interpolate-limit-area-outside"></a>`pandas.arrays.SparseArray.interpolate(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-sparsearray-interpolate-limit-direction-backward"></a>`pandas.arrays.SparseArray.interpolate(limit_direction='backward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-sparsearray-interpolate-limit-direction-both"></a>`pandas.arrays.SparseArray.interpolate(limit_direction='both')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-sparsearray-interpolate-limit-direction-forward"></a>`pandas.arrays.SparseArray.interpolate(limit_direction='forward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. docstring
- [ ] <a id="arrays-sparsearray-interpolate-method-akima"></a>`pandas.arrays.SparseArray.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-barycentric"></a>`pandas.arrays.SparseArray.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-cubic"></a>`pandas.arrays.SparseArray.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-cubicspline"></a>`pandas.arrays.SparseArray.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-from-derivatives"></a>`pandas.arrays.SparseArray.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-index"></a>`pandas.arrays.SparseArray.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-krogh"></a>`pandas.arrays.SparseArray.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-linear"></a>`pandas.arrays.SparseArray.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-nearest"></a>`pandas.arrays.SparseArray.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-pchip"></a>`pandas.arrays.SparseArray.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-piecewise-polynomial"></a>`pandas.arrays.SparseArray.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-polynomial"></a>`pandas.arrays.SparseArray.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-quadratic"></a>`pandas.arrays.SparseArray.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-slinear"></a>`pandas.arrays.SparseArray.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-spline"></a>`pandas.arrays.SparseArray.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-time"></a>`pandas.arrays.SparseArray.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-values"></a>`pandas.arrays.SparseArray.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-sparsearray-interpolate-method-zero"></a>`pandas.arrays.SparseArray.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-arrays-sparsearray-kurt"></a>

## [`pandas.arrays.SparseArray.kurt`](../../objects/arrays/SparseArray.md#arrays-sparsearray-kurt)

- [ ] <a id="arrays-sparsearray-kurt-skipna-false"></a>`pandas.arrays.SparseArray.kurt(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-kurt-skipna-true"></a>`pandas.arrays.SparseArray.kurt(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-map"></a>

## [`pandas.arrays.SparseArray.map`](../../objects/arrays/SparseArray.md#arrays-sparsearray-map)

- [ ] <a id="arrays-sparsearray-map-na-action-ignore"></a>`pandas.arrays.SparseArray.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="arrays-sparsearray-map-na-action-none"></a>`pandas.arrays.SparseArray.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-arrays-sparsearray-max"></a>

## [`pandas.arrays.SparseArray.max`](../../objects/arrays/SparseArray.md#arrays-sparsearray-max)

- [ ] <a id="arrays-sparsearray-max-skipna-false"></a>`pandas.arrays.SparseArray.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-max-skipna-true"></a>`pandas.arrays.SparseArray.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-mean"></a>

## [`pandas.arrays.SparseArray.mean`](../../objects/arrays/SparseArray.md#arrays-sparsearray-mean)

- [ ] <a id="arrays-sparsearray-mean-axis-columns"></a>`pandas.arrays.SparseArray.mean(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="arrays-sparsearray-mean-axis-index"></a>`pandas.arrays.SparseArray.mean(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="arrays-sparsearray-mean-axis-rows"></a>`pandas.arrays.SparseArray.mean(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="arrays-sparsearray-mean-skipna-false"></a>`pandas.arrays.SparseArray.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-mean-skipna-true"></a>`pandas.arrays.SparseArray.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-median"></a>

## [`pandas.arrays.SparseArray.median`](../../objects/arrays/SparseArray.md#arrays-sparsearray-median)

- [ ] <a id="arrays-sparsearray-median-skipna-false"></a>`pandas.arrays.SparseArray.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-median-skipna-true"></a>`pandas.arrays.SparseArray.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-memory-usage"></a>

## [`pandas.arrays.SparseArray.memory_usage`](../../objects/arrays/SparseArray.md#arrays-sparsearray-memory-usage)

- [ ] <a id="arrays-sparsearray-memory-usage-deep-false"></a>`pandas.arrays.SparseArray.memory_usage(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-sparsearray-memory-usage-deep-true"></a>`pandas.arrays.SparseArray.memory_usage(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-min"></a>

## [`pandas.arrays.SparseArray.min`](../../objects/arrays/SparseArray.md#arrays-sparsearray-min)

- [ ] <a id="arrays-sparsearray-min-skipna-false"></a>`pandas.arrays.SparseArray.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-min-skipna-true"></a>`pandas.arrays.SparseArray.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-prod"></a>

## [`pandas.arrays.SparseArray.prod`](../../objects/arrays/SparseArray.md#arrays-sparsearray-prod)

- [ ] <a id="arrays-sparsearray-prod-skipna-false"></a>`pandas.arrays.SparseArray.prod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-prod-skipna-true"></a>`pandas.arrays.SparseArray.prod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-ravel"></a>

## [`pandas.arrays.SparseArray.ravel`](../../objects/arrays/SparseArray.md#arrays-sparsearray-ravel)

- [ ] <a id="arrays-sparsearray-ravel-order-a"></a>`pandas.arrays.SparseArray.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-sparsearray-ravel-order-c"></a>`pandas.arrays.SparseArray.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-sparsearray-ravel-order-f"></a>`pandas.arrays.SparseArray.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-sparsearray-ravel-order-k"></a>`pandas.arrays.SparseArray.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. annotation
- [ ] <a id="arrays-sparsearray-ravel-order-none"></a>`pandas.arrays.SparseArray.ravel(order=None)` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring

<a id="section-pandas-arrays-sparsearray-searchsorted"></a>

## [`pandas.arrays.SparseArray.searchsorted`](../../objects/arrays/SparseArray.md#arrays-sparsearray-searchsorted)

- [ ] <a id="arrays-sparsearray-searchsorted-side-left"></a>`pandas.arrays.SparseArray.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="arrays-sparsearray-searchsorted-side-right"></a>`pandas.arrays.SparseArray.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-arrays-sparsearray-sem"></a>

## [`pandas.arrays.SparseArray.sem`](../../objects/arrays/SparseArray.md#arrays-sparsearray-sem)

- [ ] <a id="arrays-sparsearray-sem-skipna-false"></a>`pandas.arrays.SparseArray.sem(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-sem-skipna-true"></a>`pandas.arrays.SparseArray.sem(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-skew"></a>

## [`pandas.arrays.SparseArray.skew`](../../objects/arrays/SparseArray.md#arrays-sparsearray-skew)

- [ ] <a id="arrays-sparsearray-skew-skipna-false"></a>`pandas.arrays.SparseArray.skew(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-skew-skipna-true"></a>`pandas.arrays.SparseArray.skew(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-sort"></a>

## [`pandas.arrays.SparseArray.sort`](../../objects/arrays/SparseArray.md#arrays-sparsearray-sort)

- [ ] <a id="arrays-sparsearray-sort-ascending-false"></a>`pandas.arrays.SparseArray.sort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-sparsearray-sort-ascending-true"></a>`pandas.arrays.SparseArray.sort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-sparsearray-sort-kind-heapsort"></a>`pandas.arrays.SparseArray.sort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-sparsearray-sort-kind-mergesort"></a>`pandas.arrays.SparseArray.sort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-sparsearray-sort-kind-quicksort"></a>`pandas.arrays.SparseArray.sort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-sparsearray-sort-kind-stable"></a>`pandas.arrays.SparseArray.sort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-sparsearray-sort-na-position-first"></a>`pandas.arrays.SparseArray.sort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-sparsearray-sort-na-position-last"></a>`pandas.arrays.SparseArray.sort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-sparsearray-std"></a>

## [`pandas.arrays.SparseArray.std`](../../objects/arrays/SparseArray.md#arrays-sparsearray-std)

- [ ] <a id="arrays-sparsearray-std-skipna-false"></a>`pandas.arrays.SparseArray.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-std-skipna-true"></a>`pandas.arrays.SparseArray.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-sum"></a>

## [`pandas.arrays.SparseArray.sum`](../../objects/arrays/SparseArray.md#arrays-sparsearray-sum)

- [ ] <a id="arrays-sparsearray-sum-skipna-false"></a>`pandas.arrays.SparseArray.sum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-sum-skipna-true"></a>`pandas.arrays.SparseArray.sum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-take"></a>

## [`pandas.arrays.SparseArray.take`](../../objects/arrays/SparseArray.md#arrays-sparsearray-take)

- [ ] <a id="arrays-sparsearray-take-allow-fill-false"></a>`pandas.arrays.SparseArray.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-sparsearray-take-allow-fill-true"></a>`pandas.arrays.SparseArray.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-to-numpy"></a>

## [`pandas.arrays.SparseArray.to_numpy`](../../objects/arrays/SparseArray.md#arrays-sparsearray-to-numpy)

- [ ] <a id="arrays-sparsearray-to-numpy-copy-false"></a>`pandas.arrays.SparseArray.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-sparsearray-to-numpy-copy-true"></a>`pandas.arrays.SparseArray.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-value-counts"></a>

## [`pandas.arrays.SparseArray.value_counts`](../../objects/arrays/SparseArray.md#arrays-sparsearray-value-counts)

- [ ] <a id="arrays-sparsearray-value-counts-dropna-false"></a>`pandas.arrays.SparseArray.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="arrays-sparsearray-value-counts-dropna-true"></a>`pandas.arrays.SparseArray.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-arrays-sparsearray-var"></a>

## [`pandas.arrays.SparseArray.var`](../../objects/arrays/SparseArray.md#arrays-sparsearray-var)

- [ ] <a id="arrays-sparsearray-var-skipna-false"></a>`pandas.arrays.SparseArray.var(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-sparsearray-var-skipna-true"></a>`pandas.arrays.SparseArray.var(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-array"></a>

## [`pandas.arrays.StringArray.__array__`](../../objects/arrays/StringArray.md#arrays-stringarray-array)

- [ ] <a id="arrays-stringarray-array-copy-false"></a>`pandas.arrays.StringArray.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-stringarray-array-copy-none"></a>`pandas.arrays.StringArray.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-stringarray-array-copy-true"></a>`pandas.arrays.StringArray.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-arrays-stringarray-accumulate"></a>

## [`pandas.arrays.StringArray._accumulate`](../../objects/arrays/StringArray.md#arrays-stringarray-accumulate)

- [ ] <a id="arrays-stringarray-accumulate-skipna-false"></a>`pandas.arrays.StringArray._accumulate(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-accumulate-skipna-true"></a>`pandas.arrays.StringArray._accumulate(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-formatter"></a>

## [`pandas.arrays.StringArray._formatter`](../../objects/arrays/StringArray.md#arrays-stringarray-formatter)

- [ ] <a id="arrays-stringarray-formatter-boxed-false"></a>`pandas.arrays.StringArray._formatter(boxed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-stringarray-formatter-boxed-true"></a>`pandas.arrays.StringArray._formatter(boxed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-arrays-stringarray-from-sequence"></a>

## [`pandas.arrays.StringArray._from_sequence`](../../objects/arrays/StringArray.md#arrays-stringarray-from-sequence)

- [ ] <a id="arrays-stringarray-from-sequence-copy-false"></a>`pandas.arrays.StringArray._from_sequence(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-stringarray-from-sequence-copy-true"></a>`pandas.arrays.StringArray._from_sequence(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-stringarray-from-sequence-of-strings"></a>

## [`pandas.arrays.StringArray._from_sequence_of_strings`](../../objects/arrays/StringArray.md#arrays-stringarray-from-sequence-of-strings)

- [ ] <a id="arrays-stringarray-from-sequence-of-strings-copy-false"></a>`pandas.arrays.StringArray._from_sequence_of_strings(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-stringarray-from-sequence-of-strings-copy-true"></a>`pandas.arrays.StringArray._from_sequence_of_strings(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-stringarray-hash-pandas-object"></a>

## [`pandas.arrays.StringArray._hash_pandas_object`](../../objects/arrays/StringArray.md#arrays-stringarray-hash-pandas-object)

- [ ] <a id="arrays-stringarray-hash-pandas-object-categorize-false"></a>`pandas.arrays.StringArray._hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-stringarray-hash-pandas-object-categorize-true"></a>`pandas.arrays.StringArray._hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-stringarray-pad-or-backfill"></a>

## [`pandas.arrays.StringArray._pad_or_backfill`](../../objects/arrays/StringArray.md#arrays-stringarray-pad-or-backfill)

- [ ] <a id="arrays-stringarray-pad-or-backfill-copy-false"></a>`pandas.arrays.StringArray._pad_or_backfill(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-stringarray-pad-or-backfill-copy-true"></a>`pandas.arrays.StringArray._pad_or_backfill(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-stringarray-pad-or-backfill-limit-area-inside"></a>`pandas.arrays.StringArray._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-stringarray-pad-or-backfill-limit-area-outside"></a>`pandas.arrays.StringArray._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-stringarray-pad-or-backfill-limit-area-none"></a>`pandas.arrays.StringArray._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-stringarray-pad-or-backfill-method-backfill"></a>`pandas.arrays.StringArray._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-stringarray-pad-or-backfill-method-bfill"></a>`pandas.arrays.StringArray._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-stringarray-pad-or-backfill-method-ffill"></a>`pandas.arrays.StringArray._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-stringarray-pad-or-backfill-method-pad"></a>`pandas.arrays.StringArray._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-arrays-stringarray-reduce"></a>

## [`pandas.arrays.StringArray._reduce`](../../objects/arrays/StringArray.md#arrays-stringarray-reduce-2)

- [ ] <a id="arrays-stringarray-reduce-keepdims-false"></a>`pandas.arrays.StringArray._reduce(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-stringarray-reduce-keepdims-true"></a>`pandas.arrays.StringArray._reduce(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-stringarray-reduce-skipna-false"></a>`pandas.arrays.StringArray._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-reduce-skipna-true"></a>`pandas.arrays.StringArray._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-all"></a>

## [`pandas.arrays.StringArray.all`](../../objects/arrays/StringArray.md#arrays-stringarray-all)

- [ ] <a id="arrays-stringarray-all-skipna-false"></a>`pandas.arrays.StringArray.all(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-all-skipna-true"></a>`pandas.arrays.StringArray.all(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-any"></a>

## [`pandas.arrays.StringArray.any`](../../objects/arrays/StringArray.md#arrays-stringarray-any)

- [ ] <a id="arrays-stringarray-any-skipna-false"></a>`pandas.arrays.StringArray.any(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-any-skipna-true"></a>`pandas.arrays.StringArray.any(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-argmax"></a>

## [`pandas.arrays.StringArray.argmax`](../../objects/arrays/StringArray.md#arrays-stringarray-argmax)

- [ ] <a id="arrays-stringarray-argmax-skipna-false"></a>`pandas.arrays.StringArray.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-argmax-skipna-true"></a>`pandas.arrays.StringArray.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-argmin"></a>

## [`pandas.arrays.StringArray.argmin`](../../objects/arrays/StringArray.md#arrays-stringarray-argmin)

- [ ] <a id="arrays-stringarray-argmin-skipna-false"></a>`pandas.arrays.StringArray.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-argmin-skipna-true"></a>`pandas.arrays.StringArray.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-argsort"></a>

## [`pandas.arrays.StringArray.argsort`](../../objects/arrays/StringArray.md#arrays-stringarray-argsort)

- [ ] <a id="arrays-stringarray-argsort-ascending-false"></a>`pandas.arrays.StringArray.argsort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-stringarray-argsort-ascending-true"></a>`pandas.arrays.StringArray.argsort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-stringarray-argsort-kind-heapsort"></a>`pandas.arrays.StringArray.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-stringarray-argsort-kind-mergesort"></a>`pandas.arrays.StringArray.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-stringarray-argsort-kind-quicksort"></a>`pandas.arrays.StringArray.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-stringarray-argsort-kind-stable"></a>`pandas.arrays.StringArray.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-stringarray-argsort-na-position-first"></a>`pandas.arrays.StringArray.argsort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-stringarray-argsort-na-position-last"></a>`pandas.arrays.StringArray.argsort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-stringarray-astype"></a>

## [`pandas.arrays.StringArray.astype`](../../objects/arrays/StringArray.md#arrays-stringarray-astype)

- [ ] <a id="arrays-stringarray-astype-copy-false"></a>`pandas.arrays.StringArray.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-stringarray-astype-copy-true"></a>`pandas.arrays.StringArray.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-stringarray-duplicated"></a>

## [`pandas.arrays.StringArray.duplicated`](../../objects/arrays/StringArray.md#arrays-stringarray-duplicated)

- [ ] <a id="arrays-stringarray-duplicated-keep-first"></a>`pandas.arrays.StringArray.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-stringarray-duplicated-keep-last"></a>`pandas.arrays.StringArray.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-stringarray-duplicated-keep-false"></a>`pandas.arrays.StringArray.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-arrays-stringarray-factorize"></a>

## [`pandas.arrays.StringArray.factorize`](../../objects/arrays/StringArray.md#arrays-stringarray-factorize)

- [ ] <a id="arrays-stringarray-factorize-use-na-sentinel-false"></a>`pandas.arrays.StringArray.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="arrays-stringarray-factorize-use-na-sentinel-true"></a>`pandas.arrays.StringArray.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-arrays-stringarray-fillna"></a>

## [`pandas.arrays.StringArray.fillna`](../../objects/arrays/StringArray.md#arrays-stringarray-fillna)

- [ ] <a id="arrays-stringarray-fillna-copy-false"></a>`pandas.arrays.StringArray.fillna(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-stringarray-fillna-copy-true"></a>`pandas.arrays.StringArray.fillna(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-stringarray-interpolate"></a>

## [`pandas.arrays.StringArray.interpolate`](../../objects/arrays/StringArray.md#arrays-stringarray-interpolate)

- [ ] <a id="arrays-stringarray-interpolate-copy-false"></a>`pandas.arrays.StringArray.interpolate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-stringarray-interpolate-copy-true"></a>`pandas.arrays.StringArray.interpolate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-akima"></a>`pandas.arrays.StringArray.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-barycentric"></a>`pandas.arrays.StringArray.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-cubic"></a>`pandas.arrays.StringArray.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-cubicspline"></a>`pandas.arrays.StringArray.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-from-derivatives"></a>`pandas.arrays.StringArray.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-index"></a>`pandas.arrays.StringArray.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-krogh"></a>`pandas.arrays.StringArray.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-linear"></a>`pandas.arrays.StringArray.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-nearest"></a>`pandas.arrays.StringArray.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-pchip"></a>`pandas.arrays.StringArray.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-piecewise-polynomial"></a>`pandas.arrays.StringArray.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-polynomial"></a>`pandas.arrays.StringArray.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-quadratic"></a>`pandas.arrays.StringArray.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-slinear"></a>`pandas.arrays.StringArray.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-spline"></a>`pandas.arrays.StringArray.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-time"></a>`pandas.arrays.StringArray.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-values"></a>`pandas.arrays.StringArray.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-stringarray-interpolate-method-zero"></a>`pandas.arrays.StringArray.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-arrays-stringarray-kurt"></a>

## [`pandas.arrays.StringArray.kurt`](../../objects/arrays/StringArray.md#arrays-stringarray-kurt)

- [ ] <a id="arrays-stringarray-kurt-skipna-false"></a>`pandas.arrays.StringArray.kurt(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-kurt-skipna-true"></a>`pandas.arrays.StringArray.kurt(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-map"></a>

## [`pandas.arrays.StringArray.map`](../../objects/arrays/StringArray.md#arrays-stringarray-map)

- [ ] <a id="arrays-stringarray-map-na-action-ignore"></a>`pandas.arrays.StringArray.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="arrays-stringarray-map-na-action-none"></a>`pandas.arrays.StringArray.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-arrays-stringarray-max"></a>

## [`pandas.arrays.StringArray.max`](../../objects/arrays/StringArray.md#arrays-stringarray-max)

- [ ] <a id="arrays-stringarray-max-skipna-false"></a>`pandas.arrays.StringArray.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-max-skipna-true"></a>`pandas.arrays.StringArray.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-mean"></a>

## [`pandas.arrays.StringArray.mean`](../../objects/arrays/StringArray.md#arrays-stringarray-mean)

- [ ] <a id="arrays-stringarray-mean-skipna-false"></a>`pandas.arrays.StringArray.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-mean-skipna-true"></a>`pandas.arrays.StringArray.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-median"></a>

## [`pandas.arrays.StringArray.median`](../../objects/arrays/StringArray.md#arrays-stringarray-median)

- [ ] <a id="arrays-stringarray-median-skipna-false"></a>`pandas.arrays.StringArray.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-median-skipna-true"></a>`pandas.arrays.StringArray.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-memory-usage"></a>

## [`pandas.arrays.StringArray.memory_usage`](../../objects/arrays/StringArray.md#arrays-stringarray-memory-usage)

- [ ] <a id="arrays-stringarray-memory-usage-deep-false"></a>`pandas.arrays.StringArray.memory_usage(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-stringarray-memory-usage-deep-true"></a>`pandas.arrays.StringArray.memory_usage(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-stringarray-min"></a>

## [`pandas.arrays.StringArray.min`](../../objects/arrays/StringArray.md#arrays-stringarray-min)

- [ ] <a id="arrays-stringarray-min-skipna-false"></a>`pandas.arrays.StringArray.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-min-skipna-true"></a>`pandas.arrays.StringArray.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-prod"></a>

## [`pandas.arrays.StringArray.prod`](../../objects/arrays/StringArray.md#arrays-stringarray-prod)

- [ ] <a id="arrays-stringarray-prod-skipna-false"></a>`pandas.arrays.StringArray.prod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-prod-skipna-true"></a>`pandas.arrays.StringArray.prod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-searchsorted"></a>

## [`pandas.arrays.StringArray.searchsorted`](../../objects/arrays/StringArray.md#arrays-stringarray-searchsorted)

- [ ] <a id="arrays-stringarray-searchsorted-side-left"></a>`pandas.arrays.StringArray.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="arrays-stringarray-searchsorted-side-right"></a>`pandas.arrays.StringArray.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-arrays-stringarray-sem"></a>

## [`pandas.arrays.StringArray.sem`](../../objects/arrays/StringArray.md#arrays-stringarray-sem)

- [ ] <a id="arrays-stringarray-sem-skipna-false"></a>`pandas.arrays.StringArray.sem(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-sem-skipna-true"></a>`pandas.arrays.StringArray.sem(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-skew"></a>

## [`pandas.arrays.StringArray.skew`](../../objects/arrays/StringArray.md#arrays-stringarray-skew)

- [ ] <a id="arrays-stringarray-skew-skipna-false"></a>`pandas.arrays.StringArray.skew(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-skew-skipna-true"></a>`pandas.arrays.StringArray.skew(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-sort"></a>

## [`pandas.arrays.StringArray.sort`](../../objects/arrays/StringArray.md#arrays-stringarray-sort)

- [ ] <a id="arrays-stringarray-sort-ascending-false"></a>`pandas.arrays.StringArray.sort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-stringarray-sort-ascending-true"></a>`pandas.arrays.StringArray.sort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-stringarray-sort-kind-heapsort"></a>`pandas.arrays.StringArray.sort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-stringarray-sort-kind-mergesort"></a>`pandas.arrays.StringArray.sort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-stringarray-sort-kind-quicksort"></a>`pandas.arrays.StringArray.sort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-stringarray-sort-kind-stable"></a>`pandas.arrays.StringArray.sort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-stringarray-sort-na-position-first"></a>`pandas.arrays.StringArray.sort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-stringarray-sort-na-position-last"></a>`pandas.arrays.StringArray.sort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-stringarray-std"></a>

## [`pandas.arrays.StringArray.std`](../../objects/arrays/StringArray.md#arrays-stringarray-std)

- [ ] <a id="arrays-stringarray-std-skipna-false"></a>`pandas.arrays.StringArray.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-std-skipna-true"></a>`pandas.arrays.StringArray.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-sum"></a>

## [`pandas.arrays.StringArray.sum`](../../objects/arrays/StringArray.md#arrays-stringarray-sum)

- [ ] <a id="arrays-stringarray-sum-skipna-false"></a>`pandas.arrays.StringArray.sum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-sum-skipna-true"></a>`pandas.arrays.StringArray.sum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-stringarray-take"></a>

## [`pandas.arrays.StringArray.take`](../../objects/arrays/StringArray.md#arrays-stringarray-take)

- [ ] <a id="arrays-stringarray-take-allow-fill-false"></a>`pandas.arrays.StringArray.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-stringarray-take-allow-fill-true"></a>`pandas.arrays.StringArray.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default

<a id="section-pandas-arrays-stringarray-to-numpy"></a>

## [`pandas.arrays.StringArray.to_numpy`](../../objects/arrays/StringArray.md#arrays-stringarray-to-numpy)

- [ ] <a id="arrays-stringarray-to-numpy-copy-false"></a>`pandas.arrays.StringArray.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-stringarray-to-numpy-copy-true"></a>`pandas.arrays.StringArray.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-stringarray-value-counts"></a>

## [`pandas.arrays.StringArray.value_counts`](../../objects/arrays/StringArray.md#arrays-stringarray-value-counts)

- [ ] <a id="arrays-stringarray-value-counts-dropna-false"></a>`pandas.arrays.StringArray.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="arrays-stringarray-value-counts-dropna-true"></a>`pandas.arrays.StringArray.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-arrays-stringarray-var"></a>

## [`pandas.arrays.StringArray.var`](../../objects/arrays/StringArray.md#arrays-stringarray-var)

- [ ] <a id="arrays-stringarray-var-skipna-false"></a>`pandas.arrays.StringArray.var(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-stringarray-var-skipna-true"></a>`pandas.arrays.StringArray.var(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-array"></a>

## [`pandas.arrays.TimedeltaArray.__array__`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-array)

- [ ] <a id="arrays-timedeltaarray-array-copy-false"></a>`pandas.arrays.TimedeltaArray.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-timedeltaarray-array-copy-none"></a>`pandas.arrays.TimedeltaArray.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-timedeltaarray-array-copy-true"></a>`pandas.arrays.TimedeltaArray.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-arrays-timedeltaarray-accumulate"></a>

## [`pandas.arrays.TimedeltaArray._accumulate`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-accumulate)

- [ ] <a id="arrays-timedeltaarray-accumulate-skipna-false"></a>`pandas.arrays.TimedeltaArray._accumulate(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-accumulate-skipna-true"></a>`pandas.arrays.TimedeltaArray._accumulate(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-formatter"></a>

## [`pandas.arrays.TimedeltaArray._formatter`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-formatter)

- [ ] <a id="arrays-timedeltaarray-formatter-boxed-false"></a>`pandas.arrays.TimedeltaArray._formatter(boxed=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-formatter-boxed-true"></a>`pandas.arrays.TimedeltaArray._formatter(boxed=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-from-sequence"></a>

## [`pandas.arrays.TimedeltaArray._from_sequence`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-from-sequence)

- [ ] <a id="arrays-timedeltaarray-from-sequence-copy-false"></a>`pandas.arrays.TimedeltaArray._from_sequence(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-from-sequence-copy-true"></a>`pandas.arrays.TimedeltaArray._from_sequence(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-from-sequence-of-strings"></a>

## [`pandas.arrays.TimedeltaArray._from_sequence_of_strings`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-from-sequence-of-strings)

- [ ] <a id="arrays-timedeltaarray-from-sequence-of-strings-copy-false"></a>`pandas.arrays.TimedeltaArray._from_sequence_of_strings(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-from-sequence-of-strings-copy-true"></a>`pandas.arrays.TimedeltaArray._from_sequence_of_strings(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-hash-pandas-object"></a>

## [`pandas.arrays.TimedeltaArray._hash_pandas_object`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-hash-pandas-object)

- [ ] <a id="arrays-timedeltaarray-hash-pandas-object-categorize-false"></a>`pandas.arrays.TimedeltaArray._hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="arrays-timedeltaarray-hash-pandas-object-categorize-true"></a>`pandas.arrays.TimedeltaArray._hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-arrays-timedeltaarray-pad-or-backfill"></a>

## [`pandas.arrays.TimedeltaArray._pad_or_backfill`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-pad-or-backfill)

- [ ] <a id="arrays-timedeltaarray-pad-or-backfill-copy-false"></a>`pandas.arrays.TimedeltaArray._pad_or_backfill(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-pad-or-backfill-copy-true"></a>`pandas.arrays.TimedeltaArray._pad_or_backfill(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-pad-or-backfill-limit-area-inside"></a>`pandas.arrays.TimedeltaArray._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-timedeltaarray-pad-or-backfill-limit-area-outside"></a>`pandas.arrays.TimedeltaArray._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-timedeltaarray-pad-or-backfill-limit-area-none"></a>`pandas.arrays.TimedeltaArray._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="arrays-timedeltaarray-pad-or-backfill-method-backfill"></a>`pandas.arrays.TimedeltaArray._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-timedeltaarray-pad-or-backfill-method-bfill"></a>`pandas.arrays.TimedeltaArray._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-timedeltaarray-pad-or-backfill-method-ffill"></a>`pandas.arrays.TimedeltaArray._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="arrays-timedeltaarray-pad-or-backfill-method-pad"></a>`pandas.arrays.TimedeltaArray._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-arrays-timedeltaarray-reduce"></a>

## [`pandas.arrays.TimedeltaArray._reduce`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-reduce-2)

- [ ] <a id="arrays-timedeltaarray-reduce-keepdims-false"></a>`pandas.arrays.TimedeltaArray._reduce(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-reduce-keepdims-true"></a>`pandas.arrays.TimedeltaArray._reduce(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-reduce-skipna-false"></a>`pandas.arrays.TimedeltaArray._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-reduce-skipna-true"></a>`pandas.arrays.TimedeltaArray._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-all"></a>

## [`pandas.arrays.TimedeltaArray.all`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-all)

- [ ] <a id="arrays-timedeltaarray-all-skipna-false"></a>`pandas.arrays.TimedeltaArray.all(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-all-skipna-true"></a>`pandas.arrays.TimedeltaArray.all(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-any"></a>

## [`pandas.arrays.TimedeltaArray.any`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-any)

- [ ] <a id="arrays-timedeltaarray-any-skipna-false"></a>`pandas.arrays.TimedeltaArray.any(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-any-skipna-true"></a>`pandas.arrays.TimedeltaArray.any(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-argmax"></a>

## [`pandas.arrays.TimedeltaArray.argmax`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-argmax)

- [ ] <a id="arrays-timedeltaarray-argmax-skipna-false"></a>`pandas.arrays.TimedeltaArray.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-argmax-skipna-true"></a>`pandas.arrays.TimedeltaArray.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-argmin"></a>

## [`pandas.arrays.TimedeltaArray.argmin`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-argmin)

- [ ] <a id="arrays-timedeltaarray-argmin-skipna-false"></a>`pandas.arrays.TimedeltaArray.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-argmin-skipna-true"></a>`pandas.arrays.TimedeltaArray.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-argsort"></a>

## [`pandas.arrays.TimedeltaArray.argsort`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-argsort)

- [ ] <a id="arrays-timedeltaarray-argsort-ascending-false"></a>`pandas.arrays.TimedeltaArray.argsort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-argsort-ascending-true"></a>`pandas.arrays.TimedeltaArray.argsort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-argsort-kind-heapsort"></a>`pandas.arrays.TimedeltaArray.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-timedeltaarray-argsort-kind-mergesort"></a>`pandas.arrays.TimedeltaArray.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-timedeltaarray-argsort-kind-quicksort"></a>`pandas.arrays.TimedeltaArray.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-timedeltaarray-argsort-kind-stable"></a>`pandas.arrays.TimedeltaArray.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-timedeltaarray-argsort-na-position-first"></a>`pandas.arrays.TimedeltaArray.argsort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-timedeltaarray-argsort-na-position-last"></a>`pandas.arrays.TimedeltaArray.argsort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-timedeltaarray-as-unit"></a>

## [`pandas.arrays.TimedeltaArray.as_unit`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-as-unit)

- [ ] <a id="arrays-timedeltaarray-as-unit-round-ok-false"></a>`pandas.arrays.TimedeltaArray.as_unit(round_ok=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-as-unit-round-ok-true"></a>`pandas.arrays.TimedeltaArray.as_unit(round_ok=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-as-unit-unit-ms"></a>`pandas.arrays.TimedeltaArray.as_unit(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="arrays-timedeltaarray-as-unit-unit-ns"></a>`pandas.arrays.TimedeltaArray.as_unit(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="arrays-timedeltaarray-as-unit-unit-s"></a>`pandas.arrays.TimedeltaArray.as_unit(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="arrays-timedeltaarray-as-unit-unit-us"></a>`pandas.arrays.TimedeltaArray.as_unit(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation

<a id="section-pandas-arrays-timedeltaarray-astype"></a>

## [`pandas.arrays.TimedeltaArray.astype`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-astype)

- [ ] <a id="arrays-timedeltaarray-astype-copy-false"></a>`pandas.arrays.TimedeltaArray.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-astype-copy-true"></a>`pandas.arrays.TimedeltaArray.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-ceil"></a>

## [`pandas.arrays.TimedeltaArray.ceil`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-ceil)

- [ ] <a id="arrays-timedeltaarray-ceil-ambiguous-nat"></a>`pandas.arrays.TimedeltaArray.ceil(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-ceil-ambiguous-infer"></a>`pandas.arrays.TimedeltaArray.ceil(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-ceil-ambiguous-raise"></a>`pandas.arrays.TimedeltaArray.ceil(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-ceil-ambiguous-false"></a>`pandas.arrays.TimedeltaArray.ceil(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-ceil-ambiguous-true"></a>`pandas.arrays.TimedeltaArray.ceil(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-ceil-nonexistent-nat"></a>`pandas.arrays.TimedeltaArray.ceil(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-ceil-nonexistent-raise"></a>`pandas.arrays.TimedeltaArray.ceil(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-ceil-nonexistent-shift-backward"></a>`pandas.arrays.TimedeltaArray.ceil(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-ceil-nonexistent-shift-forward"></a>`pandas.arrays.TimedeltaArray.ceil(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation

<a id="section-pandas-arrays-timedeltaarray-duplicated"></a>

## [`pandas.arrays.TimedeltaArray.duplicated`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-duplicated)

- [ ] <a id="arrays-timedeltaarray-duplicated-keep-first"></a>`pandas.arrays.TimedeltaArray.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-timedeltaarray-duplicated-keep-last"></a>`pandas.arrays.TimedeltaArray.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="arrays-timedeltaarray-duplicated-keep-false"></a>`pandas.arrays.TimedeltaArray.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-arrays-timedeltaarray-factorize"></a>

## [`pandas.arrays.TimedeltaArray.factorize`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-factorize)

- [ ] <a id="arrays-timedeltaarray-factorize-sort-false"></a>`pandas.arrays.TimedeltaArray.factorize(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-factorize-sort-true"></a>`pandas.arrays.TimedeltaArray.factorize(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-factorize-use-na-sentinel-false"></a>`pandas.arrays.TimedeltaArray.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-factorize-use-na-sentinel-true"></a>`pandas.arrays.TimedeltaArray.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-fillna"></a>

## [`pandas.arrays.TimedeltaArray.fillna`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-fillna)

- [ ] <a id="arrays-timedeltaarray-fillna-copy-false"></a>`pandas.arrays.TimedeltaArray.fillna(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-fillna-copy-true"></a>`pandas.arrays.TimedeltaArray.fillna(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-floor"></a>

## [`pandas.arrays.TimedeltaArray.floor`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-floor)

- [ ] <a id="arrays-timedeltaarray-floor-ambiguous-nat"></a>`pandas.arrays.TimedeltaArray.floor(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-floor-ambiguous-infer"></a>`pandas.arrays.TimedeltaArray.floor(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-floor-ambiguous-raise"></a>`pandas.arrays.TimedeltaArray.floor(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-floor-ambiguous-false"></a>`pandas.arrays.TimedeltaArray.floor(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-floor-ambiguous-true"></a>`pandas.arrays.TimedeltaArray.floor(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-floor-nonexistent-nat"></a>`pandas.arrays.TimedeltaArray.floor(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-floor-nonexistent-raise"></a>`pandas.arrays.TimedeltaArray.floor(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-floor-nonexistent-shift-backward"></a>`pandas.arrays.TimedeltaArray.floor(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-floor-nonexistent-shift-forward"></a>`pandas.arrays.TimedeltaArray.floor(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation

<a id="section-pandas-arrays-timedeltaarray-interpolate"></a>

## [`pandas.arrays.TimedeltaArray.interpolate`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-interpolate)

- [ ] <a id="arrays-timedeltaarray-interpolate-copy-false"></a>`pandas.arrays.TimedeltaArray.interpolate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-copy-true"></a>`pandas.arrays.TimedeltaArray.interpolate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-akima"></a>`pandas.arrays.TimedeltaArray.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-barycentric"></a>`pandas.arrays.TimedeltaArray.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-cubic"></a>`pandas.arrays.TimedeltaArray.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-cubicspline"></a>`pandas.arrays.TimedeltaArray.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-from-derivatives"></a>`pandas.arrays.TimedeltaArray.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-index"></a>`pandas.arrays.TimedeltaArray.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-krogh"></a>`pandas.arrays.TimedeltaArray.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-linear"></a>`pandas.arrays.TimedeltaArray.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-nearest"></a>`pandas.arrays.TimedeltaArray.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-pchip"></a>`pandas.arrays.TimedeltaArray.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-piecewise-polynomial"></a>`pandas.arrays.TimedeltaArray.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-polynomial"></a>`pandas.arrays.TimedeltaArray.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-quadratic"></a>`pandas.arrays.TimedeltaArray.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-slinear"></a>`pandas.arrays.TimedeltaArray.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-spline"></a>`pandas.arrays.TimedeltaArray.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-time"></a>`pandas.arrays.TimedeltaArray.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-values"></a>`pandas.arrays.TimedeltaArray.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="arrays-timedeltaarray-interpolate-method-zero"></a>`pandas.arrays.TimedeltaArray.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-arrays-timedeltaarray-map"></a>

## [`pandas.arrays.TimedeltaArray.map`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-map)

- [ ] <a id="arrays-timedeltaarray-map-na-action-ignore"></a>`pandas.arrays.TimedeltaArray.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="arrays-timedeltaarray-map-na-action-none"></a>`pandas.arrays.TimedeltaArray.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-arrays-timedeltaarray-max"></a>

## [`pandas.arrays.TimedeltaArray.max`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-max)

- [ ] <a id="arrays-timedeltaarray-max-skipna-false"></a>`pandas.arrays.TimedeltaArray.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-max-skipna-true"></a>`pandas.arrays.TimedeltaArray.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-mean"></a>

## [`pandas.arrays.TimedeltaArray.mean`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-mean)

- [ ] <a id="arrays-timedeltaarray-mean-skipna-false"></a>`pandas.arrays.TimedeltaArray.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-mean-skipna-true"></a>`pandas.arrays.TimedeltaArray.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-median"></a>

## [`pandas.arrays.TimedeltaArray.median`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-median)

- [ ] <a id="arrays-timedeltaarray-median-skipna-false"></a>`pandas.arrays.TimedeltaArray.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-median-skipna-true"></a>`pandas.arrays.TimedeltaArray.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-min"></a>

## [`pandas.arrays.TimedeltaArray.min`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-min)

- [ ] <a id="arrays-timedeltaarray-min-skipna-false"></a>`pandas.arrays.TimedeltaArray.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-min-skipna-true"></a>`pandas.arrays.TimedeltaArray.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-round"></a>

## [`pandas.arrays.TimedeltaArray.round`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-round)

- [ ] <a id="arrays-timedeltaarray-round-ambiguous-nat"></a>`pandas.arrays.TimedeltaArray.round(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-round-ambiguous-infer"></a>`pandas.arrays.TimedeltaArray.round(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-round-ambiguous-raise"></a>`pandas.arrays.TimedeltaArray.round(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-round-ambiguous-false"></a>`pandas.arrays.TimedeltaArray.round(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-round-ambiguous-true"></a>`pandas.arrays.TimedeltaArray.round(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-round-nonexistent-nat"></a>`pandas.arrays.TimedeltaArray.round(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-round-nonexistent-raise"></a>`pandas.arrays.TimedeltaArray.round(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-round-nonexistent-shift-backward"></a>`pandas.arrays.TimedeltaArray.round(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="arrays-timedeltaarray-round-nonexistent-shift-forward"></a>`pandas.arrays.TimedeltaArray.round(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation

<a id="section-pandas-arrays-timedeltaarray-searchsorted"></a>

## [`pandas.arrays.TimedeltaArray.searchsorted`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-searchsorted)

- [ ] <a id="arrays-timedeltaarray-searchsorted-side-left"></a>`pandas.arrays.TimedeltaArray.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="arrays-timedeltaarray-searchsorted-side-right"></a>`pandas.arrays.TimedeltaArray.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-arrays-timedeltaarray-sort"></a>

## [`pandas.arrays.TimedeltaArray.sort`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-sort)

- [ ] <a id="arrays-timedeltaarray-sort-ascending-false"></a>`pandas.arrays.TimedeltaArray.sort(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-sort-ascending-true"></a>`pandas.arrays.TimedeltaArray.sort(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-sort-kind-heapsort"></a>`pandas.arrays.TimedeltaArray.sort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-timedeltaarray-sort-kind-mergesort"></a>`pandas.arrays.TimedeltaArray.sort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-timedeltaarray-sort-kind-quicksort"></a>`pandas.arrays.TimedeltaArray.sort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-timedeltaarray-sort-kind-stable"></a>`pandas.arrays.TimedeltaArray.sort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation
- [ ] <a id="arrays-timedeltaarray-sort-na-position-first"></a>`pandas.arrays.TimedeltaArray.sort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring
- [ ] <a id="arrays-timedeltaarray-sort-na-position-last"></a>`pandas.arrays.TimedeltaArray.sort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring

<a id="section-pandas-arrays-timedeltaarray-std"></a>

## [`pandas.arrays.TimedeltaArray.std`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-std)

- [ ] <a id="arrays-timedeltaarray-std-keepdims-false"></a>`pandas.arrays.TimedeltaArray.std(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-std-keepdims-true"></a>`pandas.arrays.TimedeltaArray.std(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-std-skipna-false"></a>`pandas.arrays.TimedeltaArray.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-std-skipna-true"></a>`pandas.arrays.TimedeltaArray.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-sum"></a>

## [`pandas.arrays.TimedeltaArray.sum`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-sum)

- [ ] <a id="arrays-timedeltaarray-sum-keepdims-false"></a>`pandas.arrays.TimedeltaArray.sum(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-sum-keepdims-true"></a>`pandas.arrays.TimedeltaArray.sum(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-sum-skipna-false"></a>`pandas.arrays.TimedeltaArray.sum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-sum-skipna-true"></a>`pandas.arrays.TimedeltaArray.sum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-take"></a>

## [`pandas.arrays.TimedeltaArray.take`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-take)

- [ ] <a id="arrays-timedeltaarray-take-allow-fill-false"></a>`pandas.arrays.TimedeltaArray.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-take-allow-fill-true"></a>`pandas.arrays.TimedeltaArray.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-to-numpy"></a>

## [`pandas.arrays.TimedeltaArray.to_numpy`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-to-numpy)

- [ ] <a id="arrays-timedeltaarray-to-numpy-copy-false"></a>`pandas.arrays.TimedeltaArray.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-to-numpy-copy-true"></a>`pandas.arrays.TimedeltaArray.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-value-counts"></a>

## [`pandas.arrays.TimedeltaArray.value_counts`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-value-counts)

- [ ] <a id="arrays-timedeltaarray-value-counts-dropna-false"></a>`pandas.arrays.TimedeltaArray.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="arrays-timedeltaarray-value-counts-dropna-true"></a>`pandas.arrays.TimedeltaArray.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-arrays-timedeltaarray-view"></a>

## [`pandas.arrays.TimedeltaArray.view`](../../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-view)

- [ ] <a id="arrays-timedeltaarray-view-dtype-m8-ns"></a>`pandas.arrays.TimedeltaArray.view(dtype='M8[ns]')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. declaration
- [ ] <a id="arrays-timedeltaarray-view-dtype-m8-ns-2"></a>`pandas.arrays.TimedeltaArray.view(dtype='m8[ns]')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. declaration
- [ ] <a id="arrays-timedeltaarray-view-dtype-none"></a>`pandas.arrays.TimedeltaArray.view(dtype=None)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
