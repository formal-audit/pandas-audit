# Parameter choices for Index objects

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

<a id="section-pandas-categoricalindex"></a>

## [`pandas.CategoricalIndex`](../../reference/indexing.md#categoricalindex)

- [ ] <a id="categoricalindex-copy-false"></a>`pandas.CategoricalIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="categoricalindex-copy-true"></a>`pandas.CategoricalIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="categoricalindex-dtype-category"></a>`pandas.CategoricalIndex(dtype='category')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. docstring, manual
- [ ] <a id="categoricalindex-dtype-none"></a>`pandas.CategoricalIndex(dtype=None)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="categoricalindex-ordered-false"></a>`pandas.CategoricalIndex(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="categoricalindex-ordered-none"></a>`pandas.CategoricalIndex(ordered=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="categoricalindex-ordered-true"></a>`pandas.CategoricalIndex(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual

<a id="section-pandas-categoricalindex-map"></a>

## [`pandas.CategoricalIndex.map`](../../reference/indexing.md#categoricalindex-map)

- [ ] <a id="categoricalindex-map-na-action-ignore"></a>`pandas.CategoricalIndex.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation, manual
- [ ] <a id="categoricalindex-map-na-action-none"></a>`pandas.CategoricalIndex.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation, manual

<a id="section-pandas-categoricalindex-reorder-categories"></a>

## [`pandas.CategoricalIndex.reorder_categories`](../../reference/indexing.md#categoricalindex-reorder-categories)

- [ ] <a id="categoricalindex-reorder-categories-ordered-false"></a>`pandas.CategoricalIndex.reorder_categories(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="categoricalindex-reorder-categories-ordered-none"></a>`pandas.CategoricalIndex.reorder_categories(ordered=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="categoricalindex-reorder-categories-ordered-true"></a>`pandas.CategoricalIndex.reorder_categories(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual

<a id="section-pandas-categoricalindex-set-categories"></a>

## [`pandas.CategoricalIndex.set_categories`](../../reference/indexing.md#categoricalindex-set-categories)

- [ ] <a id="categoricalindex-set-categories-ordered-false"></a>`pandas.CategoricalIndex.set_categories(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="categoricalindex-set-categories-ordered-none"></a>`pandas.CategoricalIndex.set_categories(ordered=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="categoricalindex-set-categories-ordered-true"></a>`pandas.CategoricalIndex.set_categories(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="categoricalindex-set-categories-rename-false"></a>`pandas.CategoricalIndex.set_categories(rename=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="categoricalindex-set-categories-rename-true"></a>`pandas.CategoricalIndex.set_categories(rename=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-datetimeindex"></a>

## [`pandas.DatetimeIndex`](../../reference/indexing.md#datetimeindex)

- [ ] <a id="datetimeindex-ambiguous-nat"></a>`pandas.DatetimeIndex(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-ambiguous-infer"></a>`pandas.DatetimeIndex(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-ambiguous-raise"></a>`pandas.DatetimeIndex(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="datetimeindex-ambiguous-false"></a>`pandas.DatetimeIndex(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="datetimeindex-ambiguous-true"></a>`pandas.DatetimeIndex(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="datetimeindex-copy-false"></a>`pandas.DatetimeIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="datetimeindex-copy-none"></a>`pandas.DatetimeIndex(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="datetimeindex-copy-true"></a>`pandas.DatetimeIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="datetimeindex-dayfirst-false"></a>`pandas.DatetimeIndex(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, manual
- [ ] <a id="datetimeindex-dayfirst-true"></a>`pandas.DatetimeIndex(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, manual
- [ ] <a id="datetimeindex-yearfirst-false"></a>`pandas.DatetimeIndex(yearfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, manual
- [ ] <a id="datetimeindex-yearfirst-true"></a>`pandas.DatetimeIndex(yearfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, manual

<a id="section-pandas-datetimeindex-as-unit"></a>

## [`pandas.DatetimeIndex.as_unit`](../../reference/indexing.md#datetimeindex-as-unit)

- [ ] <a id="datetimeindex-as-unit-unit-ms"></a>`pandas.DatetimeIndex.as_unit(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="datetimeindex-as-unit-unit-ns"></a>`pandas.DatetimeIndex.as_unit(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="datetimeindex-as-unit-unit-s"></a>`pandas.DatetimeIndex.as_unit(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="datetimeindex-as-unit-unit-us"></a>`pandas.DatetimeIndex.as_unit(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual

<a id="section-pandas-datetimeindex-ceil"></a>

## [`pandas.DatetimeIndex.ceil`](../../reference/indexing.md#datetimeindex-ceil)

- [ ] <a id="datetimeindex-ceil-ambiguous-nat"></a>`pandas.DatetimeIndex.ceil(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-ceil-ambiguous-infer"></a>`pandas.DatetimeIndex.ceil(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-ceil-ambiguous-raise"></a>`pandas.DatetimeIndex.ceil(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="datetimeindex-ceil-ambiguous-false"></a>`pandas.DatetimeIndex.ceil(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="datetimeindex-ceil-ambiguous-true"></a>`pandas.DatetimeIndex.ceil(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="datetimeindex-ceil-nonexistent-nat"></a>`pandas.DatetimeIndex.ceil(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-ceil-nonexistent-raise"></a>`pandas.DatetimeIndex.ceil(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="datetimeindex-ceil-nonexistent-shift-backward"></a>`pandas.DatetimeIndex.ceil(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-ceil-nonexistent-shift-forward"></a>`pandas.DatetimeIndex.ceil(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list

<a id="section-pandas-datetimeindex-floor"></a>

## [`pandas.DatetimeIndex.floor`](../../reference/indexing.md#datetimeindex-floor)

- [ ] <a id="datetimeindex-floor-ambiguous-nat"></a>`pandas.DatetimeIndex.floor(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-floor-ambiguous-infer"></a>`pandas.DatetimeIndex.floor(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-floor-ambiguous-raise"></a>`pandas.DatetimeIndex.floor(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="datetimeindex-floor-ambiguous-false"></a>`pandas.DatetimeIndex.floor(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="datetimeindex-floor-ambiguous-true"></a>`pandas.DatetimeIndex.floor(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="datetimeindex-floor-nonexistent-nat"></a>`pandas.DatetimeIndex.floor(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-floor-nonexistent-raise"></a>`pandas.DatetimeIndex.floor(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="datetimeindex-floor-nonexistent-shift-backward"></a>`pandas.DatetimeIndex.floor(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-floor-nonexistent-shift-forward"></a>`pandas.DatetimeIndex.floor(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list

<a id="section-pandas-datetimeindex-indexer-at-time"></a>

## [`pandas.DatetimeIndex.indexer_at_time`](../../reference/indexing.md#datetimeindex-indexer-at-time)

- [ ] <a id="datetimeindex-indexer-at-time-asof-false"></a>`pandas.DatetimeIndex.indexer_at_time(asof=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="datetimeindex-indexer-at-time-asof-true"></a>`pandas.DatetimeIndex.indexer_at_time(asof=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-datetimeindex-indexer-between-time"></a>

## [`pandas.DatetimeIndex.indexer_between_time`](../../reference/indexing.md#datetimeindex-indexer-between-time)

- [ ] <a id="datetimeindex-indexer-between-time-include-end-false"></a>`pandas.DatetimeIndex.indexer_between_time(include_end=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="datetimeindex-indexer-between-time-include-end-true"></a>`pandas.DatetimeIndex.indexer_between_time(include_end=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="datetimeindex-indexer-between-time-include-start-false"></a>`pandas.DatetimeIndex.indexer_between_time(include_start=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="datetimeindex-indexer-between-time-include-start-true"></a>`pandas.DatetimeIndex.indexer_between_time(include_start=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-datetimeindex-mean"></a>

## [`pandas.DatetimeIndex.mean`](../../reference/indexing.md#datetimeindex-mean)

- [ ] <a id="datetimeindex-mean-skipna-false"></a>`pandas.DatetimeIndex.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="datetimeindex-mean-skipna-true"></a>`pandas.DatetimeIndex.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-datetimeindex-round"></a>

## [`pandas.DatetimeIndex.round`](../../reference/indexing.md#datetimeindex-round)

- [ ] <a id="datetimeindex-round-ambiguous-nat"></a>`pandas.DatetimeIndex.round(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-round-ambiguous-infer"></a>`pandas.DatetimeIndex.round(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-round-ambiguous-raise"></a>`pandas.DatetimeIndex.round(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="datetimeindex-round-ambiguous-false"></a>`pandas.DatetimeIndex.round(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="datetimeindex-round-ambiguous-true"></a>`pandas.DatetimeIndex.round(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="datetimeindex-round-nonexistent-nat"></a>`pandas.DatetimeIndex.round(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-round-nonexistent-raise"></a>`pandas.DatetimeIndex.round(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="datetimeindex-round-nonexistent-shift-backward"></a>`pandas.DatetimeIndex.round(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-round-nonexistent-shift-forward"></a>`pandas.DatetimeIndex.round(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list

<a id="section-pandas-datetimeindex-std"></a>

## [`pandas.DatetimeIndex.std`](../../reference/indexing.md#datetimeindex-std)

- [ ] <a id="datetimeindex-std-keepdims-false"></a>`pandas.DatetimeIndex.std(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default, manual
- [ ] <a id="datetimeindex-std-keepdims-true"></a>`pandas.DatetimeIndex.std(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default, manual
- [ ] <a id="datetimeindex-std-skipna-false"></a>`pandas.DatetimeIndex.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="datetimeindex-std-skipna-true"></a>`pandas.DatetimeIndex.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-datetimeindex-to-frame"></a>

## [`pandas.DatetimeIndex.to_frame`](../../reference/indexing.md#datetimeindex-to-frame)

- [ ] <a id="datetimeindex-to-frame-index-false"></a>`pandas.DatetimeIndex.to_frame(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="datetimeindex-to-frame-index-true"></a>`pandas.DatetimeIndex.to_frame(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual

<a id="section-pandas-datetimeindex-tz-localize"></a>

## [`pandas.DatetimeIndex.tz_localize`](../../reference/indexing.md#datetimeindex-tz-localize)

- [ ] <a id="datetimeindex-tz-localize-ambiguous-nat"></a>`pandas.DatetimeIndex.tz_localize(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-tz-localize-ambiguous-infer"></a>`pandas.DatetimeIndex.tz_localize(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-tz-localize-ambiguous-raise"></a>`pandas.DatetimeIndex.tz_localize(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="datetimeindex-tz-localize-ambiguous-false"></a>`pandas.DatetimeIndex.tz_localize(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="datetimeindex-tz-localize-ambiguous-true"></a>`pandas.DatetimeIndex.tz_localize(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="datetimeindex-tz-localize-nonexistent-nat"></a>`pandas.DatetimeIndex.tz_localize(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-tz-localize-nonexistent-raise"></a>`pandas.DatetimeIndex.tz_localize(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="datetimeindex-tz-localize-nonexistent-shift-backward"></a>`pandas.DatetimeIndex.tz_localize(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="datetimeindex-tz-localize-nonexistent-shift-forward"></a>`pandas.DatetimeIndex.tz_localize(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list

<a id="section-pandas-index"></a>

## [`pandas.Index`](../../reference/indexing.md#index)

- [ ] <a id="index-copy-false"></a>`pandas.Index(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="index-copy-none"></a>`pandas.Index(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="index-copy-true"></a>`pandas.Index(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="index-tupleize-cols-false"></a>`pandas.Index(tupleize_cols=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="index-tupleize-cols-true"></a>`pandas.Index(tupleize_cols=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-index-argmax"></a>

## [`pandas.Index.argmax`](../../reference/indexing.md#index-argmax)

- [ ] <a id="index-argmax-skipna-false"></a>`pandas.Index.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="index-argmax-skipna-true"></a>`pandas.Index.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-index-argmin"></a>

## [`pandas.Index.argmin`](../../reference/indexing.md#index-argmin)

- [ ] <a id="index-argmin-skipna-false"></a>`pandas.Index.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="index-argmin-skipna-true"></a>`pandas.Index.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-index-astype"></a>

## [`pandas.Index.astype`](../../reference/indexing.md#index-astype)

- [ ] <a id="index-astype-copy-false"></a>`pandas.Index.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="index-astype-copy-true"></a>`pandas.Index.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-index-copy"></a>

## [`pandas.Index.copy`](../../reference/indexing.md#index-copy)

- [ ] <a id="index-copy-deep-false"></a>`pandas.Index.copy(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="index-copy-deep-true"></a>`pandas.Index.copy(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-index-difference"></a>

## [`pandas.Index.difference`](../../reference/indexing.md#index-difference)

- [ ] <a id="index-difference-sort-false"></a>`pandas.Index.difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, manual
- [ ] <a id="index-difference-sort-none"></a>`pandas.Index.difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="index-difference-sort-true"></a>`pandas.Index.difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, manual

<a id="section-pandas-index-drop"></a>

## [`pandas.Index.drop`](../../reference/indexing.md#index-drop)

- [ ] <a id="index-drop-errors-ignore"></a>`pandas.Index.drop(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, manual
- [ ] <a id="index-drop-errors-raise"></a>`pandas.Index.drop(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, manual

<a id="section-pandas-index-drop-duplicates"></a>

## [`pandas.Index.drop_duplicates`](../../reference/indexing.md#index-drop-duplicates)

- [ ] <a id="index-drop-duplicates-keep-first"></a>`pandas.Index.drop_duplicates(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual, manual list
- [ ] <a id="index-drop-duplicates-keep-last"></a>`pandas.Index.drop_duplicates(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual, manual list
- [ ] <a id="index-drop-duplicates-keep-false"></a>`pandas.Index.drop_duplicates(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual

<a id="section-pandas-index-dropna"></a>

## [`pandas.Index.dropna`](../../reference/indexing.md#index-dropna)

- [ ] <a id="index-dropna-how-all"></a>`pandas.Index.dropna(how='all')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="index-dropna-how-any"></a>`pandas.Index.dropna(how='any')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual

<a id="section-pandas-index-duplicated"></a>

## [`pandas.Index.duplicated`](../../reference/indexing.md#index-duplicated)

- [ ] <a id="index-duplicated-keep-first"></a>`pandas.Index.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual, manual list
- [ ] <a id="index-duplicated-keep-last"></a>`pandas.Index.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual, manual list
- [ ] <a id="index-duplicated-keep-false"></a>`pandas.Index.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual

<a id="section-pandas-index-factorize"></a>

## [`pandas.Index.factorize`](../../reference/indexing.md#index-factorize)

- [ ] <a id="index-factorize-sort-false"></a>`pandas.Index.factorize(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="index-factorize-sort-true"></a>`pandas.Index.factorize(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="index-factorize-use-na-sentinel-false"></a>`pandas.Index.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default, manual
- [ ] <a id="index-factorize-use-na-sentinel-true"></a>`pandas.Index.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default, manual

<a id="section-pandas-index-get-indexer"></a>

## [`pandas.Index.get_indexer`](../../reference/indexing.md#index-get-indexer)

- [ ] <a id="index-get-indexer-method-backfill"></a>`pandas.Index.get_indexer(method='backfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="index-get-indexer-method-bfill"></a>`pandas.Index.get_indexer(method='bfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="index-get-indexer-method-ffill"></a>`pandas.Index.get_indexer(method='ffill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="index-get-indexer-method-nearest"></a>`pandas.Index.get_indexer(method='nearest')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="index-get-indexer-method-pad"></a>`pandas.Index.get_indexer(method='pad')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="index-get-indexer-method-none"></a>`pandas.Index.get_indexer(method=None)` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual

<a id="section-pandas-index-get-slice-bound"></a>

## [`pandas.Index.get_slice_bound`](../../reference/indexing.md#index-get-slice-bound)

- [ ] <a id="index-get-slice-bound-side-left"></a>`pandas.Index.get_slice_bound(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, manual
- [ ] <a id="index-get-slice-bound-side-right"></a>`pandas.Index.get_slice_bound(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, manual

<a id="section-pandas-index-infer-objects"></a>

## [`pandas.Index.infer_objects`](../../reference/indexing.md#index-infer-objects)

- [ ] <a id="index-infer-objects-copy-false"></a>`pandas.Index.infer_objects(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="index-infer-objects-copy-true"></a>`pandas.Index.infer_objects(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-index-intersection"></a>

## [`pandas.Index.intersection`](../../reference/indexing.md#index-intersection)

- [ ] <a id="index-intersection-sort-false"></a>`pandas.Index.intersection(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="index-intersection-sort-true"></a>`pandas.Index.intersection(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-index-join"></a>

## [`pandas.Index.join`](../../reference/indexing.md#index-join)

- [ ] <a id="index-join-how-inner"></a>`pandas.Index.join(how='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration, manual
- [ ] <a id="index-join-how-left"></a>`pandas.Index.join(how='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration, manual
- [ ] <a id="index-join-how-outer"></a>`pandas.Index.join(how='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration, manual
- [ ] <a id="index-join-how-right"></a>`pandas.Index.join(how='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration, manual
- [ ] <a id="index-join-return-indexers-false"></a>`pandas.Index.join(return_indexers=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="index-join-return-indexers-true"></a>`pandas.Index.join(return_indexers=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="index-join-sort-false"></a>`pandas.Index.join(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration, manual
- [ ] <a id="index-join-sort-true"></a>`pandas.Index.join(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration, manual

<a id="section-pandas-index-map"></a>

## [`pandas.Index.map`](../../reference/indexing.md#index-map)

- [ ] <a id="index-map-na-action-ignore"></a>`pandas.Index.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation, manual
- [ ] <a id="index-map-na-action-none"></a>`pandas.Index.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation, manual

<a id="section-pandas-index-max"></a>

## [`pandas.Index.max`](../../reference/indexing.md#index-max)

- [ ] <a id="index-max-skipna-false"></a>`pandas.Index.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="index-max-skipna-true"></a>`pandas.Index.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-index-memory-usage"></a>

## [`pandas.Index.memory_usage`](../../reference/indexing.md#index-memory-usage)

- [ ] <a id="index-memory-usage-deep-false"></a>`pandas.Index.memory_usage(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="index-memory-usage-deep-true"></a>`pandas.Index.memory_usage(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-index-min"></a>

## [`pandas.Index.min`](../../reference/indexing.md#index-min)

- [ ] <a id="index-min-skipna-false"></a>`pandas.Index.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="index-min-skipna-true"></a>`pandas.Index.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-index-nunique"></a>

## [`pandas.Index.nunique`](../../reference/indexing.md#index-nunique)

- [ ] <a id="index-nunique-dropna-false"></a>`pandas.Index.nunique(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="index-nunique-dropna-true"></a>`pandas.Index.nunique(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual

<a id="section-pandas-index-ravel"></a>

## [`pandas.Index.ravel`](../../reference/indexing.md#index-ravel)

- [ ] <a id="index-ravel-order-a"></a>`pandas.Index.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring, manual
- [ ] <a id="index-ravel-order-c"></a>`pandas.Index.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring, manual
- [ ] <a id="index-ravel-order-f"></a>`pandas.Index.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring, manual
- [ ] <a id="index-ravel-order-k"></a>`pandas.Index.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring, manual

<a id="section-pandas-index-reindex"></a>

## [`pandas.Index.reindex`](../../reference/indexing.md#index-reindex)

- [ ] <a id="index-reindex-method-backfill"></a>`pandas.Index.reindex(method='backfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="index-reindex-method-bfill"></a>`pandas.Index.reindex(method='bfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="index-reindex-method-ffill"></a>`pandas.Index.reindex(method='ffill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="index-reindex-method-nearest"></a>`pandas.Index.reindex(method='nearest')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="index-reindex-method-pad"></a>`pandas.Index.reindex(method='pad')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="index-reindex-method-none"></a>`pandas.Index.reindex(method=None)` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual

<a id="section-pandas-index-rename"></a>

## [`pandas.Index.rename`](../../reference/indexing.md#index-rename)

- [ ] <a id="index-rename-inplace-false"></a>`pandas.Index.rename(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration, manual
- [ ] <a id="index-rename-inplace-true"></a>`pandas.Index.rename(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration, manual

<a id="section-pandas-index-replace"></a>

## [`pandas.Index.replace`](../../reference/indexing.md#index-replace)

- [ ] <a id="index-replace-regex-false"></a>`pandas.Index.replace(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default, manual
- [ ] <a id="index-replace-regex-true"></a>`pandas.Index.replace(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default, manual

<a id="section-pandas-index-searchsorted"></a>

## [`pandas.Index.searchsorted`](../../reference/indexing.md#index-searchsorted)

- [ ] <a id="index-searchsorted-side-left"></a>`pandas.Index.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration, manual
- [ ] <a id="index-searchsorted-side-right"></a>`pandas.Index.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration, manual

<a id="section-pandas-index-set-names"></a>

## [`pandas.Index.set_names`](../../reference/indexing.md#index-set-names)

- [ ] <a id="index-set-names-inplace-false"></a>`pandas.Index.set_names(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration, manual
- [ ] <a id="index-set-names-inplace-true"></a>`pandas.Index.set_names(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration, manual

<a id="section-pandas-index-sort-values"></a>

## [`pandas.Index.sort_values`](../../reference/indexing.md#index-sort-values)

- [ ] <a id="index-sort-values-ascending-false"></a>`pandas.Index.sort_values(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration, manual
- [ ] <a id="index-sort-values-ascending-true"></a>`pandas.Index.sort_values(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration, manual
- [ ] <a id="index-sort-values-na-position-first"></a>`pandas.Index.sort_values(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration, manual
- [ ] <a id="index-sort-values-na-position-last"></a>`pandas.Index.sort_values(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration, manual
- [ ] <a id="index-sort-values-return-indexer-false"></a>`pandas.Index.sort_values(return_indexer=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="index-sort-values-return-indexer-true"></a>`pandas.Index.sort_values(return_indexer=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual

<a id="section-pandas-index-symmetric-difference"></a>

## [`pandas.Index.symmetric_difference`](../../reference/indexing.md#index-symmetric-difference)

- [ ] <a id="index-symmetric-difference-sort-false"></a>`pandas.Index.symmetric_difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, manual
- [ ] <a id="index-symmetric-difference-sort-none"></a>`pandas.Index.symmetric_difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="index-symmetric-difference-sort-true"></a>`pandas.Index.symmetric_difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, manual

<a id="section-pandas-index-take"></a>

## [`pandas.Index.take`](../../reference/indexing.md#index-take)

- [ ] <a id="index-take-allow-fill-false"></a>`pandas.Index.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, manual
- [ ] <a id="index-take-allow-fill-true"></a>`pandas.Index.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation, manual
- [ ] <a id="index-take-axis-columns"></a>`pandas.Index.take(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="index-take-axis-index"></a>`pandas.Index.take(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="index-take-axis-rows"></a>`pandas.Index.take(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="index-take-axis-0"></a>`pandas.Index.take(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-index-to-frame"></a>

## [`pandas.Index.to_frame`](../../reference/indexing.md#index-to-frame)

- [ ] <a id="index-to-frame-index-false"></a>`pandas.Index.to_frame(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="index-to-frame-index-true"></a>`pandas.Index.to_frame(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual

<a id="section-pandas-index-to-numpy"></a>

## [`pandas.Index.to_numpy`](../../reference/indexing.md#index-to-numpy)

- [ ] <a id="index-to-numpy-copy-false"></a>`pandas.Index.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="index-to-numpy-copy-true"></a>`pandas.Index.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-index-union"></a>

## [`pandas.Index.union`](../../reference/indexing.md#index-union)

- [ ] <a id="index-union-sort-false"></a>`pandas.Index.union(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, manual
- [ ] <a id="index-union-sort-none"></a>`pandas.Index.union(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="index-union-sort-true"></a>`pandas.Index.union(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, manual

<a id="section-pandas-index-value-counts"></a>

## [`pandas.Index.value_counts`](../../reference/indexing.md#index-value-counts)

- [ ] <a id="index-value-counts-ascending-false"></a>`pandas.Index.value_counts(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="index-value-counts-ascending-true"></a>`pandas.Index.value_counts(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="index-value-counts-dropna-false"></a>`pandas.Index.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="index-value-counts-dropna-true"></a>`pandas.Index.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="index-value-counts-normalize-false"></a>`pandas.Index.value_counts(normalize=False)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default, manual
- [ ] <a id="index-value-counts-normalize-true"></a>`pandas.Index.value_counts(normalize=True)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default, manual
- [ ] <a id="index-value-counts-sort-false"></a>`pandas.Index.value_counts(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="index-value-counts-sort-true"></a>`pandas.Index.value_counts(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-index-where"></a>

## [`pandas.Index.where`](../../reference/indexing.md#index-where)

- [ ] <a id="index-where-cond-false"></a>`pandas.Index.where(cond=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="index-where-cond-true"></a>`pandas.Index.where(cond=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual

<a id="section-pandas-intervalindex"></a>

## [`pandas.IntervalIndex`](../../reference/indexing.md#intervalindex)

- [ ] <a id="intervalindex-closed-both"></a>`pandas.IntervalIndex(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-closed-left"></a>`pandas.IntervalIndex(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-closed-neither"></a>`pandas.IntervalIndex(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-closed-right"></a>`pandas.IntervalIndex(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-closed-none"></a>`pandas.IntervalIndex(closed=None)` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="intervalindex-copy-false"></a>`pandas.IntervalIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="intervalindex-copy-none"></a>`pandas.IntervalIndex(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="intervalindex-copy-true"></a>`pandas.IntervalIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="intervalindex-verify-integrity-false"></a>`pandas.IntervalIndex(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="intervalindex-verify-integrity-true"></a>`pandas.IntervalIndex(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-intervalindex-from-arrays"></a>

## [`pandas.IntervalIndex.from_arrays`](../../reference/indexing.md#intervalindex-from-arrays)

- [ ] <a id="intervalindex-from-arrays-closed-both"></a>`pandas.IntervalIndex.from_arrays(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-from-arrays-closed-left"></a>`pandas.IntervalIndex.from_arrays(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-from-arrays-closed-neither"></a>`pandas.IntervalIndex.from_arrays(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-from-arrays-closed-right"></a>`pandas.IntervalIndex.from_arrays(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-from-arrays-copy-false"></a>`pandas.IntervalIndex.from_arrays(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="intervalindex-from-arrays-copy-true"></a>`pandas.IntervalIndex.from_arrays(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-intervalindex-from-breaks"></a>

## [`pandas.IntervalIndex.from_breaks`](../../reference/indexing.md#intervalindex-from-breaks)

- [ ] <a id="intervalindex-from-breaks-closed-both"></a>`pandas.IntervalIndex.from_breaks(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-from-breaks-closed-left"></a>`pandas.IntervalIndex.from_breaks(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-from-breaks-closed-neither"></a>`pandas.IntervalIndex.from_breaks(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-from-breaks-closed-right"></a>`pandas.IntervalIndex.from_breaks(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-from-breaks-copy-false"></a>`pandas.IntervalIndex.from_breaks(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="intervalindex-from-breaks-copy-true"></a>`pandas.IntervalIndex.from_breaks(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-intervalindex-from-tuples"></a>

## [`pandas.IntervalIndex.from_tuples`](../../reference/indexing.md#intervalindex-from-tuples)

- [ ] <a id="intervalindex-from-tuples-closed-both"></a>`pandas.IntervalIndex.from_tuples(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-from-tuples-closed-left"></a>`pandas.IntervalIndex.from_tuples(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-from-tuples-closed-neither"></a>`pandas.IntervalIndex.from_tuples(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-from-tuples-closed-right"></a>`pandas.IntervalIndex.from_tuples(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-from-tuples-copy-false"></a>`pandas.IntervalIndex.from_tuples(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="intervalindex-from-tuples-copy-true"></a>`pandas.IntervalIndex.from_tuples(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-intervalindex-get-indexer"></a>

## [`pandas.IntervalIndex.get_indexer`](../../reference/indexing.md#intervalindex-get-indexer)

- [ ] <a id="intervalindex-get-indexer-method-backfill"></a>`pandas.IntervalIndex.get_indexer(method='backfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="intervalindex-get-indexer-method-bfill"></a>`pandas.IntervalIndex.get_indexer(method='bfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="intervalindex-get-indexer-method-ffill"></a>`pandas.IntervalIndex.get_indexer(method='ffill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="intervalindex-get-indexer-method-nearest"></a>`pandas.IntervalIndex.get_indexer(method='nearest')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="intervalindex-get-indexer-method-pad"></a>`pandas.IntervalIndex.get_indexer(method='pad')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="intervalindex-get-indexer-method-none"></a>`pandas.IntervalIndex.get_indexer(method=None)` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual

<a id="section-pandas-intervalindex-set-closed"></a>

## [`pandas.IntervalIndex.set_closed`](../../reference/indexing.md#intervalindex-set-closed)

- [ ] <a id="intervalindex-set-closed-closed-both"></a>`pandas.IntervalIndex.set_closed(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-set-closed-closed-left"></a>`pandas.IntervalIndex.set_closed(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-set-closed-closed-neither"></a>`pandas.IntervalIndex.set_closed(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="intervalindex-set-closed-closed-right"></a>`pandas.IntervalIndex.set_closed(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual

<a id="section-pandas-intervalindex-to-tuples"></a>

## [`pandas.IntervalIndex.to_tuples`](../../reference/indexing.md#intervalindex-to-tuples)

- [ ] <a id="intervalindex-to-tuples-na-tuple-false"></a>`pandas.IntervalIndex.to_tuples(na_tuple=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="intervalindex-to-tuples-na-tuple-true"></a>`pandas.IntervalIndex.to_tuples(na_tuple=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-multiindex"></a>

## [`pandas.MultiIndex`](../../reference/indexing.md#multiindex)

- [ ] <a id="multiindex-copy-false"></a>`pandas.MultiIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="multiindex-copy-true"></a>`pandas.MultiIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="multiindex-verify-integrity-false"></a>`pandas.MultiIndex(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="multiindex-verify-integrity-true"></a>`pandas.MultiIndex(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-multiindex-copy"></a>

## [`pandas.MultiIndex.copy`](../../reference/indexing.md#multiindex-copy)

- [ ] <a id="multiindex-copy-deep-false"></a>`pandas.MultiIndex.copy(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="multiindex-copy-deep-true"></a>`pandas.MultiIndex.copy(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-multiindex-drop"></a>

## [`pandas.MultiIndex.drop`](../../reference/indexing.md#multiindex-drop)

- [ ] <a id="multiindex-drop-errors-ignore"></a>`pandas.MultiIndex.drop(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="multiindex-drop-errors-raise"></a>`pandas.MultiIndex.drop(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation

<a id="section-pandas-multiindex-get-indexer"></a>

## [`pandas.MultiIndex.get_indexer`](../../reference/indexing.md#multiindex-get-indexer)

- [ ] <a id="multiindex-get-indexer-method-backfill"></a>`pandas.MultiIndex.get_indexer(method='backfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="multiindex-get-indexer-method-bfill"></a>`pandas.MultiIndex.get_indexer(method='bfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="multiindex-get-indexer-method-ffill"></a>`pandas.MultiIndex.get_indexer(method='ffill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="multiindex-get-indexer-method-nearest"></a>`pandas.MultiIndex.get_indexer(method='nearest')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="multiindex-get-indexer-method-pad"></a>`pandas.MultiIndex.get_indexer(method='pad')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual
- [ ] <a id="multiindex-get-indexer-method-none"></a>`pandas.MultiIndex.get_indexer(method=None)` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation, manual

<a id="section-pandas-multiindex-get-loc-level"></a>

## [`pandas.MultiIndex.get_loc_level`](../../reference/indexing.md#multiindex-get-loc-level)

- [ ] <a id="multiindex-get-loc-level-drop-level-false"></a>`pandas.MultiIndex.get_loc_level(drop_level=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="multiindex-get-loc-level-drop-level-true"></a>`pandas.MultiIndex.get_loc_level(drop_level=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-multiindex-set-codes"></a>

## [`pandas.MultiIndex.set_codes`](../../reference/indexing.md#multiindex-set-codes)

- [ ] <a id="multiindex-set-codes-verify-integrity-false"></a>`pandas.MultiIndex.set_codes(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="multiindex-set-codes-verify-integrity-true"></a>`pandas.MultiIndex.set_codes(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-multiindex-set-levels"></a>

## [`pandas.MultiIndex.set_levels`](../../reference/indexing.md#multiindex-set-levels)

- [ ] <a id="multiindex-set-levels-verify-integrity-false"></a>`pandas.MultiIndex.set_levels(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="multiindex-set-levels-verify-integrity-true"></a>`pandas.MultiIndex.set_levels(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-multiindex-sortlevel"></a>

## [`pandas.MultiIndex.sortlevel`](../../reference/indexing.md#multiindex-sortlevel)

- [ ] <a id="multiindex-sortlevel-ascending-false"></a>`pandas.MultiIndex.sortlevel(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="multiindex-sortlevel-ascending-true"></a>`pandas.MultiIndex.sortlevel(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="multiindex-sortlevel-na-position-first"></a>`pandas.MultiIndex.sortlevel(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. docstring, manual
- [ ] <a id="multiindex-sortlevel-na-position-last"></a>`pandas.MultiIndex.sortlevel(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. docstring, manual
- [ ] <a id="multiindex-sortlevel-sort-remaining-false"></a>`pandas.MultiIndex.sortlevel(sort_remaining=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="multiindex-sortlevel-sort-remaining-true"></a>`pandas.MultiIndex.sortlevel(sort_remaining=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-multiindex-to-frame"></a>

## [`pandas.MultiIndex.to_frame`](../../reference/indexing.md#multiindex-to-frame)

- [ ] <a id="multiindex-to-frame-allow-duplicates-false"></a>`pandas.MultiIndex.to_frame(allow_duplicates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="multiindex-to-frame-allow-duplicates-true"></a>`pandas.MultiIndex.to_frame(allow_duplicates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="multiindex-to-frame-index-false"></a>`pandas.MultiIndex.to_frame(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="multiindex-to-frame-index-true"></a>`pandas.MultiIndex.to_frame(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual

<a id="section-pandas-periodindex"></a>

## [`pandas.PeriodIndex`](../../reference/indexing.md#periodindex)

- [ ] <a id="periodindex-copy-false"></a>`pandas.PeriodIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="periodindex-copy-none"></a>`pandas.PeriodIndex(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="periodindex-copy-true"></a>`pandas.PeriodIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-periodindex-asfreq"></a>

## [`pandas.PeriodIndex.asfreq`](../../reference/indexing.md#periodindex-asfreq)

- [ ] <a id="periodindex-asfreq-how-e"></a>`pandas.PeriodIndex.asfreq(how='e')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual
- [ ] <a id="periodindex-asfreq-how-end"></a>`pandas.PeriodIndex.asfreq(how='end')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual
- [ ] <a id="periodindex-asfreq-how-s"></a>`pandas.PeriodIndex.asfreq(how='s')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual
- [ ] <a id="periodindex-asfreq-how-start"></a>`pandas.PeriodIndex.asfreq(how='start')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual

<a id="section-pandas-periodindex-to-timestamp"></a>

## [`pandas.PeriodIndex.to_timestamp`](../../reference/indexing.md#periodindex-to-timestamp)

- [ ] <a id="periodindex-to-timestamp-how-e"></a>`pandas.PeriodIndex.to_timestamp(how='e')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual
- [ ] <a id="periodindex-to-timestamp-how-end"></a>`pandas.PeriodIndex.to_timestamp(how='end')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual
- [ ] <a id="periodindex-to-timestamp-how-s"></a>`pandas.PeriodIndex.to_timestamp(how='s')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual
- [ ] <a id="periodindex-to-timestamp-how-start"></a>`pandas.PeriodIndex.to_timestamp(how='start')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual

<a id="section-pandas-rangeindex"></a>

## [`pandas.RangeIndex`](../../reference/indexing.md#rangeindex)

- [ ] <a id="rangeindex-copy-false"></a>`pandas.RangeIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="rangeindex-copy-true"></a>`pandas.RangeIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-timedeltaindex"></a>

## [`pandas.TimedeltaIndex`](../../reference/indexing.md#timedeltaindex)

- [ ] <a id="timedeltaindex-copy-false"></a>`pandas.TimedeltaIndex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="timedeltaindex-copy-none"></a>`pandas.TimedeltaIndex(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="timedeltaindex-copy-true"></a>`pandas.TimedeltaIndex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-timedeltaindex-as-unit"></a>

## [`pandas.TimedeltaIndex.as_unit`](../../reference/indexing.md#timedeltaindex-as-unit)

- [ ] <a id="timedeltaindex-as-unit-unit-ms"></a>`pandas.TimedeltaIndex.as_unit(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="timedeltaindex-as-unit-unit-ns"></a>`pandas.TimedeltaIndex.as_unit(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="timedeltaindex-as-unit-unit-s"></a>`pandas.TimedeltaIndex.as_unit(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="timedeltaindex-as-unit-unit-us"></a>`pandas.TimedeltaIndex.as_unit(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual

<a id="section-pandas-timedeltaindex-ceil"></a>

## [`pandas.TimedeltaIndex.ceil`](../../reference/indexing.md#timedeltaindex-ceil)

- [ ] <a id="timedeltaindex-ceil-ambiguous-nat"></a>`pandas.TimedeltaIndex.ceil(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual
- [ ] <a id="timedeltaindex-ceil-ambiguous-infer"></a>`pandas.TimedeltaIndex.ceil(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual
- [ ] <a id="timedeltaindex-ceil-ambiguous-raise"></a>`pandas.TimedeltaIndex.ceil(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="timedeltaindex-ceil-ambiguous-false"></a>`pandas.TimedeltaIndex.ceil(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="timedeltaindex-ceil-ambiguous-true"></a>`pandas.TimedeltaIndex.ceil(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="timedeltaindex-ceil-nonexistent-nat"></a>`pandas.TimedeltaIndex.ceil(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual
- [ ] <a id="timedeltaindex-ceil-nonexistent-raise"></a>`pandas.TimedeltaIndex.ceil(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="timedeltaindex-ceil-nonexistent-shift-backward"></a>`pandas.TimedeltaIndex.ceil(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual
- [ ] <a id="timedeltaindex-ceil-nonexistent-shift-forward"></a>`pandas.TimedeltaIndex.ceil(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual

<a id="section-pandas-timedeltaindex-floor"></a>

## [`pandas.TimedeltaIndex.floor`](../../reference/indexing.md#timedeltaindex-floor)

- [ ] <a id="timedeltaindex-floor-ambiguous-nat"></a>`pandas.TimedeltaIndex.floor(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual
- [ ] <a id="timedeltaindex-floor-ambiguous-infer"></a>`pandas.TimedeltaIndex.floor(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual
- [ ] <a id="timedeltaindex-floor-ambiguous-raise"></a>`pandas.TimedeltaIndex.floor(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="timedeltaindex-floor-ambiguous-false"></a>`pandas.TimedeltaIndex.floor(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="timedeltaindex-floor-ambiguous-true"></a>`pandas.TimedeltaIndex.floor(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="timedeltaindex-floor-nonexistent-nat"></a>`pandas.TimedeltaIndex.floor(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual
- [ ] <a id="timedeltaindex-floor-nonexistent-raise"></a>`pandas.TimedeltaIndex.floor(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="timedeltaindex-floor-nonexistent-shift-backward"></a>`pandas.TimedeltaIndex.floor(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual
- [ ] <a id="timedeltaindex-floor-nonexistent-shift-forward"></a>`pandas.TimedeltaIndex.floor(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual

<a id="section-pandas-timedeltaindex-mean"></a>

## [`pandas.TimedeltaIndex.mean`](../../reference/indexing.md#timedeltaindex-mean)

- [ ] <a id="timedeltaindex-mean-skipna-false"></a>`pandas.TimedeltaIndex.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="timedeltaindex-mean-skipna-true"></a>`pandas.TimedeltaIndex.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-timedeltaindex-round"></a>

## [`pandas.TimedeltaIndex.round`](../../reference/indexing.md#timedeltaindex-round)

- [ ] <a id="timedeltaindex-round-ambiguous-nat"></a>`pandas.TimedeltaIndex.round(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual
- [ ] <a id="timedeltaindex-round-ambiguous-infer"></a>`pandas.TimedeltaIndex.round(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual
- [ ] <a id="timedeltaindex-round-ambiguous-raise"></a>`pandas.TimedeltaIndex.round(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="timedeltaindex-round-ambiguous-false"></a>`pandas.TimedeltaIndex.round(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="timedeltaindex-round-ambiguous-true"></a>`pandas.TimedeltaIndex.round(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="timedeltaindex-round-nonexistent-nat"></a>`pandas.TimedeltaIndex.round(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual
- [ ] <a id="timedeltaindex-round-nonexistent-raise"></a>`pandas.TimedeltaIndex.round(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="timedeltaindex-round-nonexistent-shift-backward"></a>`pandas.TimedeltaIndex.round(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual
- [ ] <a id="timedeltaindex-round-nonexistent-shift-forward"></a>`pandas.TimedeltaIndex.round(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual

<a id="section-pandas-timedeltaindex-to-frame"></a>

## [`pandas.TimedeltaIndex.to_frame`](../../reference/indexing.md#timedeltaindex-to-frame)

- [ ] <a id="timedeltaindex-to-frame-index-false"></a>`pandas.TimedeltaIndex.to_frame(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="timedeltaindex-to-frame-index-true"></a>`pandas.TimedeltaIndex.to_frame(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
