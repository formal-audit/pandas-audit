# Parameter choices for Other members in indexing

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

<a id="section-pandas-categoricalindex-array"></a>

## [`pandas.CategoricalIndex.__array__`](../../objects/pandas/CategoricalIndex.md#categoricalindex-array)

- [ ] <a id="categoricalindex-array-copy-false"></a>`pandas.CategoricalIndex.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="categoricalindex-array-copy-none"></a>`pandas.CategoricalIndex.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="categoricalindex-array-copy-true"></a>`pandas.CategoricalIndex.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-categoricalindex-array-wrap"></a>

## [`pandas.CategoricalIndex.__array_wrap__`](../../objects/pandas/CategoricalIndex.md#categoricalindex-array-wrap)

- [ ] <a id="categoricalindex-array-wrap-return-scalar-false"></a>`pandas.CategoricalIndex.__array_wrap__(return_scalar=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="categoricalindex-array-wrap-return-scalar-true"></a>`pandas.CategoricalIndex.__array_wrap__(return_scalar=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-categoricalindex-argmax"></a>

## [`pandas.CategoricalIndex.argmax`](../../objects/pandas/CategoricalIndex.md#categoricalindex-argmax)

- [ ] <a id="categoricalindex-argmax-skipna-false"></a>`pandas.CategoricalIndex.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="categoricalindex-argmax-skipna-true"></a>`pandas.CategoricalIndex.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-categoricalindex-argmin"></a>

## [`pandas.CategoricalIndex.argmin`](../../objects/pandas/CategoricalIndex.md#categoricalindex-argmin)

- [ ] <a id="categoricalindex-argmin-skipna-false"></a>`pandas.CategoricalIndex.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="categoricalindex-argmin-skipna-true"></a>`pandas.CategoricalIndex.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-categoricalindex-astype"></a>

## [`pandas.CategoricalIndex.astype`](../../objects/pandas/CategoricalIndex.md#categoricalindex-astype)

- [ ] <a id="categoricalindex-astype-copy-false"></a>`pandas.CategoricalIndex.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="categoricalindex-astype-copy-true"></a>`pandas.CategoricalIndex.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-categoricalindex-copy"></a>

## [`pandas.CategoricalIndex.copy`](../../objects/pandas/CategoricalIndex.md#categoricalindex-copy-2)

- [ ] <a id="categoricalindex-copy-deep-false"></a>`pandas.CategoricalIndex.copy(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="categoricalindex-copy-deep-true"></a>`pandas.CategoricalIndex.copy(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-categoricalindex-difference"></a>

## [`pandas.CategoricalIndex.difference`](../../objects/pandas/CategoricalIndex.md#categoricalindex-difference)

- [ ] <a id="categoricalindex-difference-sort-false"></a>`pandas.CategoricalIndex.difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="categoricalindex-difference-sort-none"></a>`pandas.CategoricalIndex.difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="categoricalindex-difference-sort-true"></a>`pandas.CategoricalIndex.difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-categoricalindex-drop"></a>

## [`pandas.CategoricalIndex.drop`](../../objects/pandas/CategoricalIndex.md#categoricalindex-drop)

- [ ] <a id="categoricalindex-drop-errors-ignore"></a>`pandas.CategoricalIndex.drop(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="categoricalindex-drop-errors-raise"></a>`pandas.CategoricalIndex.drop(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation

<a id="section-pandas-categoricalindex-drop-duplicates"></a>

## [`pandas.CategoricalIndex.drop_duplicates`](../../objects/pandas/CategoricalIndex.md#categoricalindex-drop-duplicates)

- [ ] <a id="categoricalindex-drop-duplicates-keep-first"></a>`pandas.CategoricalIndex.drop_duplicates(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="categoricalindex-drop-duplicates-keep-last"></a>`pandas.CategoricalIndex.drop_duplicates(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="categoricalindex-drop-duplicates-keep-false"></a>`pandas.CategoricalIndex.drop_duplicates(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-categoricalindex-dropna"></a>

## [`pandas.CategoricalIndex.dropna`](../../objects/pandas/CategoricalIndex.md#categoricalindex-dropna)

- [ ] <a id="categoricalindex-dropna-how-all"></a>`pandas.CategoricalIndex.dropna(how='all')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="categoricalindex-dropna-how-any"></a>`pandas.CategoricalIndex.dropna(how='any')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation

<a id="section-pandas-categoricalindex-duplicated"></a>

## [`pandas.CategoricalIndex.duplicated`](../../objects/pandas/CategoricalIndex.md#categoricalindex-duplicated)

- [ ] <a id="categoricalindex-duplicated-keep-first"></a>`pandas.CategoricalIndex.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="categoricalindex-duplicated-keep-last"></a>`pandas.CategoricalIndex.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="categoricalindex-duplicated-keep-false"></a>`pandas.CategoricalIndex.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-categoricalindex-factorize"></a>

## [`pandas.CategoricalIndex.factorize`](../../objects/pandas/CategoricalIndex.md#categoricalindex-factorize)

- [ ] <a id="categoricalindex-factorize-sort-false"></a>`pandas.CategoricalIndex.factorize(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="categoricalindex-factorize-sort-true"></a>`pandas.CategoricalIndex.factorize(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="categoricalindex-factorize-use-na-sentinel-false"></a>`pandas.CategoricalIndex.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="categoricalindex-factorize-use-na-sentinel-true"></a>`pandas.CategoricalIndex.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-categoricalindex-get-indexer"></a>

## [`pandas.CategoricalIndex.get_indexer`](../../objects/pandas/CategoricalIndex.md#categoricalindex-get-indexer)

- [ ] <a id="categoricalindex-get-indexer-method-backfill"></a>`pandas.CategoricalIndex.get_indexer(method='backfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="categoricalindex-get-indexer-method-bfill"></a>`pandas.CategoricalIndex.get_indexer(method='bfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="categoricalindex-get-indexer-method-ffill"></a>`pandas.CategoricalIndex.get_indexer(method='ffill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="categoricalindex-get-indexer-method-nearest"></a>`pandas.CategoricalIndex.get_indexer(method='nearest')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="categoricalindex-get-indexer-method-pad"></a>`pandas.CategoricalIndex.get_indexer(method='pad')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="categoricalindex-get-indexer-method-none"></a>`pandas.CategoricalIndex.get_indexer(method=None)` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation

<a id="section-pandas-categoricalindex-get-slice-bound"></a>

## [`pandas.CategoricalIndex.get_slice_bound`](../../objects/pandas/CategoricalIndex.md#categoricalindex-get-slice-bound)

- [ ] <a id="categoricalindex-get-slice-bound-side-left"></a>`pandas.CategoricalIndex.get_slice_bound(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="categoricalindex-get-slice-bound-side-right"></a>`pandas.CategoricalIndex.get_slice_bound(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-categoricalindex-infer-objects"></a>

## [`pandas.CategoricalIndex.infer_objects`](../../objects/pandas/CategoricalIndex.md#categoricalindex-infer-objects)

- [ ] <a id="categoricalindex-infer-objects-copy-false"></a>`pandas.CategoricalIndex.infer_objects(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="categoricalindex-infer-objects-copy-true"></a>`pandas.CategoricalIndex.infer_objects(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-categoricalindex-intersection"></a>

## [`pandas.CategoricalIndex.intersection`](../../objects/pandas/CategoricalIndex.md#categoricalindex-intersection)

- [ ] <a id="categoricalindex-intersection-sort-false"></a>`pandas.CategoricalIndex.intersection(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="categoricalindex-intersection-sort-true"></a>`pandas.CategoricalIndex.intersection(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-categoricalindex-join"></a>

## [`pandas.CategoricalIndex.join`](../../objects/pandas/CategoricalIndex.md#categoricalindex-join)

- [ ] <a id="categoricalindex-join-how-inner"></a>`pandas.CategoricalIndex.join(how='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="categoricalindex-join-how-left"></a>`pandas.CategoricalIndex.join(how='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="categoricalindex-join-how-outer"></a>`pandas.CategoricalIndex.join(how='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="categoricalindex-join-how-right"></a>`pandas.CategoricalIndex.join(how='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="categoricalindex-join-return-indexers-false"></a>`pandas.CategoricalIndex.join(return_indexers=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="categoricalindex-join-return-indexers-true"></a>`pandas.CategoricalIndex.join(return_indexers=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="categoricalindex-join-sort-false"></a>`pandas.CategoricalIndex.join(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="categoricalindex-join-sort-true"></a>`pandas.CategoricalIndex.join(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration

<a id="section-pandas-categoricalindex-max"></a>

## [`pandas.CategoricalIndex.max`](../../objects/pandas/CategoricalIndex.md#categoricalindex-max)

- [ ] <a id="categoricalindex-max-skipna-false"></a>`pandas.CategoricalIndex.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="categoricalindex-max-skipna-true"></a>`pandas.CategoricalIndex.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-categoricalindex-memory-usage"></a>

## [`pandas.CategoricalIndex.memory_usage`](../../objects/pandas/CategoricalIndex.md#categoricalindex-memory-usage)

- [ ] <a id="categoricalindex-memory-usage-deep-false"></a>`pandas.CategoricalIndex.memory_usage(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="categoricalindex-memory-usage-deep-true"></a>`pandas.CategoricalIndex.memory_usage(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-categoricalindex-min"></a>

## [`pandas.CategoricalIndex.min`](../../objects/pandas/CategoricalIndex.md#categoricalindex-min)

- [ ] <a id="categoricalindex-min-skipna-false"></a>`pandas.CategoricalIndex.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="categoricalindex-min-skipna-true"></a>`pandas.CategoricalIndex.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-categoricalindex-nunique"></a>

## [`pandas.CategoricalIndex.nunique`](../../objects/pandas/CategoricalIndex.md#categoricalindex-nunique)

- [ ] <a id="categoricalindex-nunique-dropna-false"></a>`pandas.CategoricalIndex.nunique(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="categoricalindex-nunique-dropna-true"></a>`pandas.CategoricalIndex.nunique(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-categoricalindex-ravel"></a>

## [`pandas.CategoricalIndex.ravel`](../../objects/pandas/CategoricalIndex.md#categoricalindex-ravel)

- [ ] <a id="categoricalindex-ravel-order-a"></a>`pandas.CategoricalIndex.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="categoricalindex-ravel-order-c"></a>`pandas.CategoricalIndex.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="categoricalindex-ravel-order-f"></a>`pandas.CategoricalIndex.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="categoricalindex-ravel-order-k"></a>`pandas.CategoricalIndex.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring

<a id="section-pandas-categoricalindex-reindex"></a>

## [`pandas.CategoricalIndex.reindex`](../../objects/pandas/CategoricalIndex.md#categoricalindex-reindex)

- [ ] <a id="categoricalindex-reindex-method-backfill"></a>`pandas.CategoricalIndex.reindex(method='backfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="categoricalindex-reindex-method-bfill"></a>`pandas.CategoricalIndex.reindex(method='bfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="categoricalindex-reindex-method-ffill"></a>`pandas.CategoricalIndex.reindex(method='ffill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="categoricalindex-reindex-method-nearest"></a>`pandas.CategoricalIndex.reindex(method='nearest')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="categoricalindex-reindex-method-pad"></a>`pandas.CategoricalIndex.reindex(method='pad')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="categoricalindex-reindex-method-none"></a>`pandas.CategoricalIndex.reindex(method=None)` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation

<a id="section-pandas-categoricalindex-rename"></a>

## [`pandas.CategoricalIndex.rename`](../../objects/pandas/CategoricalIndex.md#categoricalindex-rename)

- [ ] <a id="categoricalindex-rename-inplace-false"></a>`pandas.CategoricalIndex.rename(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="categoricalindex-rename-inplace-true"></a>`pandas.CategoricalIndex.rename(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration

<a id="section-pandas-categoricalindex-replace"></a>

## [`pandas.CategoricalIndex.replace`](../../objects/pandas/CategoricalIndex.md#categoricalindex-replace)

- [ ] <a id="categoricalindex-replace-regex-false"></a>`pandas.CategoricalIndex.replace(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default
- [ ] <a id="categoricalindex-replace-regex-true"></a>`pandas.CategoricalIndex.replace(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default

<a id="section-pandas-categoricalindex-searchsorted"></a>

## [`pandas.CategoricalIndex.searchsorted`](../../objects/pandas/CategoricalIndex.md#categoricalindex-searchsorted)

- [ ] <a id="categoricalindex-searchsorted-side-left"></a>`pandas.CategoricalIndex.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration
- [ ] <a id="categoricalindex-searchsorted-side-right"></a>`pandas.CategoricalIndex.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration

<a id="section-pandas-categoricalindex-set-names"></a>

## [`pandas.CategoricalIndex.set_names`](../../objects/pandas/CategoricalIndex.md#categoricalindex-set-names)

- [ ] <a id="categoricalindex-set-names-inplace-false"></a>`pandas.CategoricalIndex.set_names(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="categoricalindex-set-names-inplace-true"></a>`pandas.CategoricalIndex.set_names(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration

<a id="section-pandas-categoricalindex-sort-values"></a>

## [`pandas.CategoricalIndex.sort_values`](../../objects/pandas/CategoricalIndex.md#categoricalindex-sort-values)

- [ ] <a id="categoricalindex-sort-values-ascending-false"></a>`pandas.CategoricalIndex.sort_values(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="categoricalindex-sort-values-ascending-true"></a>`pandas.CategoricalIndex.sort_values(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="categoricalindex-sort-values-na-position-first"></a>`pandas.CategoricalIndex.sort_values(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration
- [ ] <a id="categoricalindex-sort-values-na-position-last"></a>`pandas.CategoricalIndex.sort_values(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration
- [ ] <a id="categoricalindex-sort-values-return-indexer-false"></a>`pandas.CategoricalIndex.sort_values(return_indexer=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="categoricalindex-sort-values-return-indexer-true"></a>`pandas.CategoricalIndex.sort_values(return_indexer=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-categoricalindex-sortlevel"></a>

## [`pandas.CategoricalIndex.sortlevel`](../../objects/pandas/CategoricalIndex.md#categoricalindex-sortlevel)

- [ ] <a id="categoricalindex-sortlevel-ascending-false"></a>`pandas.CategoricalIndex.sortlevel(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="categoricalindex-sortlevel-ascending-true"></a>`pandas.CategoricalIndex.sortlevel(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="categoricalindex-sortlevel-na-position-first"></a>`pandas.CategoricalIndex.sortlevel(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="categoricalindex-sortlevel-na-position-last"></a>`pandas.CategoricalIndex.sortlevel(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="categoricalindex-sortlevel-sort-remaining-false"></a>`pandas.CategoricalIndex.sortlevel(sort_remaining=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="categoricalindex-sortlevel-sort-remaining-none"></a>`pandas.CategoricalIndex.sortlevel(sort_remaining=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="categoricalindex-sortlevel-sort-remaining-true"></a>`pandas.CategoricalIndex.sortlevel(sort_remaining=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-categoricalindex-symmetric-difference"></a>

## [`pandas.CategoricalIndex.symmetric_difference`](../../objects/pandas/CategoricalIndex.md#categoricalindex-symmetric-difference)

- [ ] <a id="categoricalindex-symmetric-difference-sort-false"></a>`pandas.CategoricalIndex.symmetric_difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="categoricalindex-symmetric-difference-sort-none"></a>`pandas.CategoricalIndex.symmetric_difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="categoricalindex-symmetric-difference-sort-true"></a>`pandas.CategoricalIndex.symmetric_difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-categoricalindex-take"></a>

## [`pandas.CategoricalIndex.take`](../../objects/pandas/CategoricalIndex.md#categoricalindex-take)

- [ ] <a id="categoricalindex-take-allow-fill-false"></a>`pandas.CategoricalIndex.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation
- [ ] <a id="categoricalindex-take-allow-fill-true"></a>`pandas.CategoricalIndex.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation
- [ ] <a id="categoricalindex-take-axis-columns"></a>`pandas.CategoricalIndex.take(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="categoricalindex-take-axis-index"></a>`pandas.CategoricalIndex.take(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="categoricalindex-take-axis-rows"></a>`pandas.CategoricalIndex.take(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="categoricalindex-take-axis-0"></a>`pandas.CategoricalIndex.take(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring

<a id="section-pandas-categoricalindex-to-frame"></a>

## [`pandas.CategoricalIndex.to_frame`](../../objects/pandas/CategoricalIndex.md#categoricalindex-to-frame)

- [ ] <a id="categoricalindex-to-frame-index-false"></a>`pandas.CategoricalIndex.to_frame(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="categoricalindex-to-frame-index-true"></a>`pandas.CategoricalIndex.to_frame(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default

<a id="section-pandas-categoricalindex-to-numpy"></a>

## [`pandas.CategoricalIndex.to_numpy`](../../objects/pandas/CategoricalIndex.md#categoricalindex-to-numpy)

- [ ] <a id="categoricalindex-to-numpy-copy-false"></a>`pandas.CategoricalIndex.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="categoricalindex-to-numpy-copy-true"></a>`pandas.CategoricalIndex.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-categoricalindex-union"></a>

## [`pandas.CategoricalIndex.union`](../../objects/pandas/CategoricalIndex.md#categoricalindex-union)

- [ ] <a id="categoricalindex-union-sort-false"></a>`pandas.CategoricalIndex.union(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="categoricalindex-union-sort-none"></a>`pandas.CategoricalIndex.union(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="categoricalindex-union-sort-true"></a>`pandas.CategoricalIndex.union(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-categoricalindex-value-counts"></a>

## [`pandas.CategoricalIndex.value_counts`](../../objects/pandas/CategoricalIndex.md#categoricalindex-value-counts)

- [ ] <a id="categoricalindex-value-counts-ascending-false"></a>`pandas.CategoricalIndex.value_counts(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="categoricalindex-value-counts-ascending-true"></a>`pandas.CategoricalIndex.value_counts(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="categoricalindex-value-counts-dropna-false"></a>`pandas.CategoricalIndex.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="categoricalindex-value-counts-dropna-true"></a>`pandas.CategoricalIndex.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="categoricalindex-value-counts-normalize-false"></a>`pandas.CategoricalIndex.value_counts(normalize=False)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default
- [ ] <a id="categoricalindex-value-counts-normalize-true"></a>`pandas.CategoricalIndex.value_counts(normalize=True)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default
- [ ] <a id="categoricalindex-value-counts-sort-false"></a>`pandas.CategoricalIndex.value_counts(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="categoricalindex-value-counts-sort-true"></a>`pandas.CategoricalIndex.value_counts(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-categoricalindex-where"></a>

## [`pandas.CategoricalIndex.where`](../../objects/pandas/CategoricalIndex.md#categoricalindex-where)

- [ ] <a id="categoricalindex-where-cond-false"></a>`pandas.CategoricalIndex.where(cond=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="categoricalindex-where-cond-true"></a>`pandas.CategoricalIndex.where(cond=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-datetimeindex-array"></a>

## [`pandas.DatetimeIndex.__array__`](../../objects/pandas/DatetimeIndex.md#datetimeindex-array)

- [ ] <a id="datetimeindex-array-copy-false"></a>`pandas.DatetimeIndex.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="datetimeindex-array-copy-none"></a>`pandas.DatetimeIndex.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="datetimeindex-array-copy-true"></a>`pandas.DatetimeIndex.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-datetimeindex-array-wrap"></a>

## [`pandas.DatetimeIndex.__array_wrap__`](../../objects/pandas/DatetimeIndex.md#datetimeindex-array-wrap)

- [ ] <a id="datetimeindex-array-wrap-return-scalar-false"></a>`pandas.DatetimeIndex.__array_wrap__(return_scalar=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="datetimeindex-array-wrap-return-scalar-true"></a>`pandas.DatetimeIndex.__array_wrap__(return_scalar=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-datetimeindex-argmax"></a>

## [`pandas.DatetimeIndex.argmax`](../../objects/pandas/DatetimeIndex.md#datetimeindex-argmax)

- [ ] <a id="datetimeindex-argmax-skipna-false"></a>`pandas.DatetimeIndex.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="datetimeindex-argmax-skipna-true"></a>`pandas.DatetimeIndex.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-datetimeindex-argmin"></a>

## [`pandas.DatetimeIndex.argmin`](../../objects/pandas/DatetimeIndex.md#datetimeindex-argmin)

- [ ] <a id="datetimeindex-argmin-skipna-false"></a>`pandas.DatetimeIndex.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="datetimeindex-argmin-skipna-true"></a>`pandas.DatetimeIndex.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-datetimeindex-astype"></a>

## [`pandas.DatetimeIndex.astype`](../../objects/pandas/DatetimeIndex.md#datetimeindex-astype)

- [ ] <a id="datetimeindex-astype-copy-false"></a>`pandas.DatetimeIndex.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="datetimeindex-astype-copy-true"></a>`pandas.DatetimeIndex.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-datetimeindex-copy"></a>

## [`pandas.DatetimeIndex.copy`](../../objects/pandas/DatetimeIndex.md#datetimeindex-copy-2)

- [ ] <a id="datetimeindex-copy-deep-false"></a>`pandas.DatetimeIndex.copy(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="datetimeindex-copy-deep-true"></a>`pandas.DatetimeIndex.copy(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-datetimeindex-difference"></a>

## [`pandas.DatetimeIndex.difference`](../../objects/pandas/DatetimeIndex.md#datetimeindex-difference)

- [ ] <a id="datetimeindex-difference-sort-false"></a>`pandas.DatetimeIndex.difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="datetimeindex-difference-sort-none"></a>`pandas.DatetimeIndex.difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="datetimeindex-difference-sort-true"></a>`pandas.DatetimeIndex.difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-datetimeindex-drop"></a>

## [`pandas.DatetimeIndex.drop`](../../objects/pandas/DatetimeIndex.md#datetimeindex-drop)

- [ ] <a id="datetimeindex-drop-errors-ignore"></a>`pandas.DatetimeIndex.drop(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="datetimeindex-drop-errors-raise"></a>`pandas.DatetimeIndex.drop(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation

<a id="section-pandas-datetimeindex-drop-duplicates"></a>

## [`pandas.DatetimeIndex.drop_duplicates`](../../objects/pandas/DatetimeIndex.md#datetimeindex-drop-duplicates)

- [ ] <a id="datetimeindex-drop-duplicates-keep-first"></a>`pandas.DatetimeIndex.drop_duplicates(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="datetimeindex-drop-duplicates-keep-last"></a>`pandas.DatetimeIndex.drop_duplicates(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="datetimeindex-drop-duplicates-keep-false"></a>`pandas.DatetimeIndex.drop_duplicates(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-datetimeindex-dropna"></a>

## [`pandas.DatetimeIndex.dropna`](../../objects/pandas/DatetimeIndex.md#datetimeindex-dropna)

- [ ] <a id="datetimeindex-dropna-how-all"></a>`pandas.DatetimeIndex.dropna(how='all')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="datetimeindex-dropna-how-any"></a>`pandas.DatetimeIndex.dropna(how='any')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation

<a id="section-pandas-datetimeindex-duplicated"></a>

## [`pandas.DatetimeIndex.duplicated`](../../objects/pandas/DatetimeIndex.md#datetimeindex-duplicated)

- [ ] <a id="datetimeindex-duplicated-keep-first"></a>`pandas.DatetimeIndex.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="datetimeindex-duplicated-keep-last"></a>`pandas.DatetimeIndex.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="datetimeindex-duplicated-keep-false"></a>`pandas.DatetimeIndex.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-datetimeindex-factorize"></a>

## [`pandas.DatetimeIndex.factorize`](../../objects/pandas/DatetimeIndex.md#datetimeindex-factorize)

- [ ] <a id="datetimeindex-factorize-sort-false"></a>`pandas.DatetimeIndex.factorize(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="datetimeindex-factorize-sort-true"></a>`pandas.DatetimeIndex.factorize(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="datetimeindex-factorize-use-na-sentinel-false"></a>`pandas.DatetimeIndex.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="datetimeindex-factorize-use-na-sentinel-true"></a>`pandas.DatetimeIndex.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-datetimeindex-get-indexer"></a>

## [`pandas.DatetimeIndex.get_indexer`](../../objects/pandas/DatetimeIndex.md#datetimeindex-get-indexer)

- [ ] <a id="datetimeindex-get-indexer-method-backfill"></a>`pandas.DatetimeIndex.get_indexer(method='backfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="datetimeindex-get-indexer-method-bfill"></a>`pandas.DatetimeIndex.get_indexer(method='bfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="datetimeindex-get-indexer-method-ffill"></a>`pandas.DatetimeIndex.get_indexer(method='ffill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="datetimeindex-get-indexer-method-nearest"></a>`pandas.DatetimeIndex.get_indexer(method='nearest')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="datetimeindex-get-indexer-method-pad"></a>`pandas.DatetimeIndex.get_indexer(method='pad')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="datetimeindex-get-indexer-method-none"></a>`pandas.DatetimeIndex.get_indexer(method=None)` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation

<a id="section-pandas-datetimeindex-get-slice-bound"></a>

## [`pandas.DatetimeIndex.get_slice_bound`](../../objects/pandas/DatetimeIndex.md#datetimeindex-get-slice-bound)

- [ ] <a id="datetimeindex-get-slice-bound-side-left"></a>`pandas.DatetimeIndex.get_slice_bound(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="datetimeindex-get-slice-bound-side-right"></a>`pandas.DatetimeIndex.get_slice_bound(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-datetimeindex-infer-objects"></a>

## [`pandas.DatetimeIndex.infer_objects`](../../objects/pandas/DatetimeIndex.md#datetimeindex-infer-objects)

- [ ] <a id="datetimeindex-infer-objects-copy-false"></a>`pandas.DatetimeIndex.infer_objects(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="datetimeindex-infer-objects-copy-true"></a>`pandas.DatetimeIndex.infer_objects(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-datetimeindex-intersection"></a>

## [`pandas.DatetimeIndex.intersection`](../../objects/pandas/DatetimeIndex.md#datetimeindex-intersection)

- [ ] <a id="datetimeindex-intersection-sort-false"></a>`pandas.DatetimeIndex.intersection(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="datetimeindex-intersection-sort-true"></a>`pandas.DatetimeIndex.intersection(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-datetimeindex-join"></a>

## [`pandas.DatetimeIndex.join`](../../objects/pandas/DatetimeIndex.md#datetimeindex-join)

- [ ] <a id="datetimeindex-join-how-inner"></a>`pandas.DatetimeIndex.join(how='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="datetimeindex-join-how-left"></a>`pandas.DatetimeIndex.join(how='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="datetimeindex-join-how-outer"></a>`pandas.DatetimeIndex.join(how='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="datetimeindex-join-how-right"></a>`pandas.DatetimeIndex.join(how='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="datetimeindex-join-return-indexers-false"></a>`pandas.DatetimeIndex.join(return_indexers=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="datetimeindex-join-return-indexers-true"></a>`pandas.DatetimeIndex.join(return_indexers=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="datetimeindex-join-sort-false"></a>`pandas.DatetimeIndex.join(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="datetimeindex-join-sort-true"></a>`pandas.DatetimeIndex.join(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration

<a id="section-pandas-datetimeindex-map"></a>

## [`pandas.DatetimeIndex.map`](../../objects/pandas/DatetimeIndex.md#datetimeindex-map)

- [ ] <a id="datetimeindex-map-na-action-ignore"></a>`pandas.DatetimeIndex.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="datetimeindex-map-na-action-none"></a>`pandas.DatetimeIndex.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-datetimeindex-max"></a>

## [`pandas.DatetimeIndex.max`](../../objects/pandas/DatetimeIndex.md#datetimeindex-max)

- [ ] <a id="datetimeindex-max-skipna-false"></a>`pandas.DatetimeIndex.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="datetimeindex-max-skipna-true"></a>`pandas.DatetimeIndex.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-datetimeindex-memory-usage"></a>

## [`pandas.DatetimeIndex.memory_usage`](../../objects/pandas/DatetimeIndex.md#datetimeindex-memory-usage)

- [ ] <a id="datetimeindex-memory-usage-deep-false"></a>`pandas.DatetimeIndex.memory_usage(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="datetimeindex-memory-usage-deep-true"></a>`pandas.DatetimeIndex.memory_usage(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-datetimeindex-min"></a>

## [`pandas.DatetimeIndex.min`](../../objects/pandas/DatetimeIndex.md#datetimeindex-min)

- [ ] <a id="datetimeindex-min-skipna-false"></a>`pandas.DatetimeIndex.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="datetimeindex-min-skipna-true"></a>`pandas.DatetimeIndex.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-datetimeindex-nunique"></a>

## [`pandas.DatetimeIndex.nunique`](../../objects/pandas/DatetimeIndex.md#datetimeindex-nunique)

- [ ] <a id="datetimeindex-nunique-dropna-false"></a>`pandas.DatetimeIndex.nunique(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="datetimeindex-nunique-dropna-true"></a>`pandas.DatetimeIndex.nunique(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-datetimeindex-ravel"></a>

## [`pandas.DatetimeIndex.ravel`](../../objects/pandas/DatetimeIndex.md#datetimeindex-ravel)

- [ ] <a id="datetimeindex-ravel-order-a"></a>`pandas.DatetimeIndex.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="datetimeindex-ravel-order-c"></a>`pandas.DatetimeIndex.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="datetimeindex-ravel-order-f"></a>`pandas.DatetimeIndex.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="datetimeindex-ravel-order-k"></a>`pandas.DatetimeIndex.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring

<a id="section-pandas-datetimeindex-reindex"></a>

## [`pandas.DatetimeIndex.reindex`](../../objects/pandas/DatetimeIndex.md#datetimeindex-reindex)

- [ ] <a id="datetimeindex-reindex-method-backfill"></a>`pandas.DatetimeIndex.reindex(method='backfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="datetimeindex-reindex-method-bfill"></a>`pandas.DatetimeIndex.reindex(method='bfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="datetimeindex-reindex-method-ffill"></a>`pandas.DatetimeIndex.reindex(method='ffill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="datetimeindex-reindex-method-nearest"></a>`pandas.DatetimeIndex.reindex(method='nearest')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="datetimeindex-reindex-method-pad"></a>`pandas.DatetimeIndex.reindex(method='pad')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="datetimeindex-reindex-method-none"></a>`pandas.DatetimeIndex.reindex(method=None)` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation

<a id="section-pandas-datetimeindex-rename"></a>

## [`pandas.DatetimeIndex.rename`](../../objects/pandas/DatetimeIndex.md#datetimeindex-rename)

- [ ] <a id="datetimeindex-rename-inplace-false"></a>`pandas.DatetimeIndex.rename(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="datetimeindex-rename-inplace-true"></a>`pandas.DatetimeIndex.rename(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration

<a id="section-pandas-datetimeindex-replace"></a>

## [`pandas.DatetimeIndex.replace`](../../objects/pandas/DatetimeIndex.md#datetimeindex-replace)

- [ ] <a id="datetimeindex-replace-regex-false"></a>`pandas.DatetimeIndex.replace(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default
- [ ] <a id="datetimeindex-replace-regex-true"></a>`pandas.DatetimeIndex.replace(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default

<a id="section-pandas-datetimeindex-searchsorted"></a>

## [`pandas.DatetimeIndex.searchsorted`](../../objects/pandas/DatetimeIndex.md#datetimeindex-searchsorted)

- [ ] <a id="datetimeindex-searchsorted-side-left"></a>`pandas.DatetimeIndex.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration
- [ ] <a id="datetimeindex-searchsorted-side-right"></a>`pandas.DatetimeIndex.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration

<a id="section-pandas-datetimeindex-set-names"></a>

## [`pandas.DatetimeIndex.set_names`](../../objects/pandas/DatetimeIndex.md#datetimeindex-set-names)

- [ ] <a id="datetimeindex-set-names-inplace-false"></a>`pandas.DatetimeIndex.set_names(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="datetimeindex-set-names-inplace-true"></a>`pandas.DatetimeIndex.set_names(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration

<a id="section-pandas-datetimeindex-sort-values"></a>

## [`pandas.DatetimeIndex.sort_values`](../../objects/pandas/DatetimeIndex.md#datetimeindex-sort-values)

- [ ] <a id="datetimeindex-sort-values-ascending-false"></a>`pandas.DatetimeIndex.sort_values(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="datetimeindex-sort-values-ascending-true"></a>`pandas.DatetimeIndex.sort_values(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="datetimeindex-sort-values-na-position-first"></a>`pandas.DatetimeIndex.sort_values(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration
- [ ] <a id="datetimeindex-sort-values-na-position-last"></a>`pandas.DatetimeIndex.sort_values(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration
- [ ] <a id="datetimeindex-sort-values-return-indexer-false"></a>`pandas.DatetimeIndex.sort_values(return_indexer=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="datetimeindex-sort-values-return-indexer-true"></a>`pandas.DatetimeIndex.sort_values(return_indexer=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-datetimeindex-sortlevel"></a>

## [`pandas.DatetimeIndex.sortlevel`](../../objects/pandas/DatetimeIndex.md#datetimeindex-sortlevel)

- [ ] <a id="datetimeindex-sortlevel-ascending-false"></a>`pandas.DatetimeIndex.sortlevel(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="datetimeindex-sortlevel-ascending-true"></a>`pandas.DatetimeIndex.sortlevel(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="datetimeindex-sortlevel-na-position-first"></a>`pandas.DatetimeIndex.sortlevel(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="datetimeindex-sortlevel-na-position-last"></a>`pandas.DatetimeIndex.sortlevel(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="datetimeindex-sortlevel-sort-remaining-false"></a>`pandas.DatetimeIndex.sortlevel(sort_remaining=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="datetimeindex-sortlevel-sort-remaining-none"></a>`pandas.DatetimeIndex.sortlevel(sort_remaining=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="datetimeindex-sortlevel-sort-remaining-true"></a>`pandas.DatetimeIndex.sortlevel(sort_remaining=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-datetimeindex-symmetric-difference"></a>

## [`pandas.DatetimeIndex.symmetric_difference`](../../objects/pandas/DatetimeIndex.md#datetimeindex-symmetric-difference)

- [ ] <a id="datetimeindex-symmetric-difference-sort-false"></a>`pandas.DatetimeIndex.symmetric_difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="datetimeindex-symmetric-difference-sort-none"></a>`pandas.DatetimeIndex.symmetric_difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="datetimeindex-symmetric-difference-sort-true"></a>`pandas.DatetimeIndex.symmetric_difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-datetimeindex-take"></a>

## [`pandas.DatetimeIndex.take`](../../objects/pandas/DatetimeIndex.md#datetimeindex-take)

- [ ] <a id="datetimeindex-take-allow-fill-false"></a>`pandas.DatetimeIndex.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation
- [ ] <a id="datetimeindex-take-allow-fill-true"></a>`pandas.DatetimeIndex.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation
- [ ] <a id="datetimeindex-take-axis-columns"></a>`pandas.DatetimeIndex.take(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="datetimeindex-take-axis-index"></a>`pandas.DatetimeIndex.take(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="datetimeindex-take-axis-rows"></a>`pandas.DatetimeIndex.take(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="datetimeindex-take-axis-0"></a>`pandas.DatetimeIndex.take(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring

<a id="section-pandas-datetimeindex-to-numpy"></a>

## [`pandas.DatetimeIndex.to_numpy`](../../objects/pandas/DatetimeIndex.md#datetimeindex-to-numpy)

- [ ] <a id="datetimeindex-to-numpy-copy-false"></a>`pandas.DatetimeIndex.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="datetimeindex-to-numpy-copy-true"></a>`pandas.DatetimeIndex.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-datetimeindex-union"></a>

## [`pandas.DatetimeIndex.union`](../../objects/pandas/DatetimeIndex.md#datetimeindex-union)

- [ ] <a id="datetimeindex-union-sort-false"></a>`pandas.DatetimeIndex.union(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="datetimeindex-union-sort-none"></a>`pandas.DatetimeIndex.union(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="datetimeindex-union-sort-true"></a>`pandas.DatetimeIndex.union(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-datetimeindex-value-counts"></a>

## [`pandas.DatetimeIndex.value_counts`](../../objects/pandas/DatetimeIndex.md#datetimeindex-value-counts)

- [ ] <a id="datetimeindex-value-counts-ascending-false"></a>`pandas.DatetimeIndex.value_counts(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="datetimeindex-value-counts-ascending-true"></a>`pandas.DatetimeIndex.value_counts(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="datetimeindex-value-counts-dropna-false"></a>`pandas.DatetimeIndex.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="datetimeindex-value-counts-dropna-true"></a>`pandas.DatetimeIndex.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="datetimeindex-value-counts-normalize-false"></a>`pandas.DatetimeIndex.value_counts(normalize=False)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default
- [ ] <a id="datetimeindex-value-counts-normalize-true"></a>`pandas.DatetimeIndex.value_counts(normalize=True)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default
- [ ] <a id="datetimeindex-value-counts-sort-false"></a>`pandas.DatetimeIndex.value_counts(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="datetimeindex-value-counts-sort-true"></a>`pandas.DatetimeIndex.value_counts(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-datetimeindex-where"></a>

## [`pandas.DatetimeIndex.where`](../../objects/pandas/DatetimeIndex.md#datetimeindex-where)

- [ ] <a id="datetimeindex-where-cond-false"></a>`pandas.DatetimeIndex.where(cond=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="datetimeindex-where-cond-true"></a>`pandas.DatetimeIndex.where(cond=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-index-array"></a>

## [`pandas.Index.__array__`](../../objects/pandas/Index.md#index-array)

- [ ] <a id="index-array-copy-false"></a>`pandas.Index.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="index-array-copy-none"></a>`pandas.Index.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="index-array-copy-true"></a>`pandas.Index.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-index-array-wrap"></a>

## [`pandas.Index.__array_wrap__`](../../objects/pandas/Index.md#index-array-wrap)

- [ ] <a id="index-array-wrap-return-scalar-false"></a>`pandas.Index.__array_wrap__(return_scalar=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="index-array-wrap-return-scalar-true"></a>`pandas.Index.__array_wrap__(return_scalar=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-index-sortlevel"></a>

## [`pandas.Index.sortlevel`](../../objects/pandas/Index.md#index-sortlevel)

- [ ] <a id="index-sortlevel-ascending-false"></a>`pandas.Index.sortlevel(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="index-sortlevel-ascending-true"></a>`pandas.Index.sortlevel(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="index-sortlevel-na-position-first"></a>`pandas.Index.sortlevel(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="index-sortlevel-na-position-last"></a>`pandas.Index.sortlevel(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="index-sortlevel-sort-remaining-false"></a>`pandas.Index.sortlevel(sort_remaining=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="index-sortlevel-sort-remaining-none"></a>`pandas.Index.sortlevel(sort_remaining=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="index-sortlevel-sort-remaining-true"></a>`pandas.Index.sortlevel(sort_remaining=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-intervalindex-array"></a>

## [`pandas.IntervalIndex.__array__`](../../objects/pandas/IntervalIndex.md#intervalindex-array)

- [ ] <a id="intervalindex-array-copy-false"></a>`pandas.IntervalIndex.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="intervalindex-array-copy-none"></a>`pandas.IntervalIndex.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="intervalindex-array-copy-true"></a>`pandas.IntervalIndex.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-intervalindex-array-wrap"></a>

## [`pandas.IntervalIndex.__array_wrap__`](../../objects/pandas/IntervalIndex.md#intervalindex-array-wrap)

- [ ] <a id="intervalindex-array-wrap-return-scalar-false"></a>`pandas.IntervalIndex.__array_wrap__(return_scalar=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="intervalindex-array-wrap-return-scalar-true"></a>`pandas.IntervalIndex.__array_wrap__(return_scalar=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-intervalindex-argmax"></a>

## [`pandas.IntervalIndex.argmax`](../../objects/pandas/IntervalIndex.md#intervalindex-argmax)

- [ ] <a id="intervalindex-argmax-skipna-false"></a>`pandas.IntervalIndex.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="intervalindex-argmax-skipna-true"></a>`pandas.IntervalIndex.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-intervalindex-argmin"></a>

## [`pandas.IntervalIndex.argmin`](../../objects/pandas/IntervalIndex.md#intervalindex-argmin)

- [ ] <a id="intervalindex-argmin-skipna-false"></a>`pandas.IntervalIndex.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="intervalindex-argmin-skipna-true"></a>`pandas.IntervalIndex.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-intervalindex-astype"></a>

## [`pandas.IntervalIndex.astype`](../../objects/pandas/IntervalIndex.md#intervalindex-astype)

- [ ] <a id="intervalindex-astype-copy-false"></a>`pandas.IntervalIndex.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="intervalindex-astype-copy-true"></a>`pandas.IntervalIndex.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-intervalindex-copy"></a>

## [`pandas.IntervalIndex.copy`](../../objects/pandas/IntervalIndex.md#intervalindex-copy-2)

- [ ] <a id="intervalindex-copy-deep-false"></a>`pandas.IntervalIndex.copy(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="intervalindex-copy-deep-true"></a>`pandas.IntervalIndex.copy(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-intervalindex-difference"></a>

## [`pandas.IntervalIndex.difference`](../../objects/pandas/IntervalIndex.md#intervalindex-difference)

- [ ] <a id="intervalindex-difference-sort-false"></a>`pandas.IntervalIndex.difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="intervalindex-difference-sort-none"></a>`pandas.IntervalIndex.difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="intervalindex-difference-sort-true"></a>`pandas.IntervalIndex.difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-intervalindex-drop"></a>

## [`pandas.IntervalIndex.drop`](../../objects/pandas/IntervalIndex.md#intervalindex-drop)

- [ ] <a id="intervalindex-drop-errors-ignore"></a>`pandas.IntervalIndex.drop(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="intervalindex-drop-errors-raise"></a>`pandas.IntervalIndex.drop(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation

<a id="section-pandas-intervalindex-drop-duplicates"></a>

## [`pandas.IntervalIndex.drop_duplicates`](../../objects/pandas/IntervalIndex.md#intervalindex-drop-duplicates)

- [ ] <a id="intervalindex-drop-duplicates-keep-first"></a>`pandas.IntervalIndex.drop_duplicates(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="intervalindex-drop-duplicates-keep-last"></a>`pandas.IntervalIndex.drop_duplicates(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="intervalindex-drop-duplicates-keep-false"></a>`pandas.IntervalIndex.drop_duplicates(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-intervalindex-dropna"></a>

## [`pandas.IntervalIndex.dropna`](../../objects/pandas/IntervalIndex.md#intervalindex-dropna)

- [ ] <a id="intervalindex-dropna-how-all"></a>`pandas.IntervalIndex.dropna(how='all')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="intervalindex-dropna-how-any"></a>`pandas.IntervalIndex.dropna(how='any')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation

<a id="section-pandas-intervalindex-duplicated"></a>

## [`pandas.IntervalIndex.duplicated`](../../objects/pandas/IntervalIndex.md#intervalindex-duplicated)

- [ ] <a id="intervalindex-duplicated-keep-first"></a>`pandas.IntervalIndex.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="intervalindex-duplicated-keep-last"></a>`pandas.IntervalIndex.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="intervalindex-duplicated-keep-false"></a>`pandas.IntervalIndex.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-intervalindex-factorize"></a>

## [`pandas.IntervalIndex.factorize`](../../objects/pandas/IntervalIndex.md#intervalindex-factorize)

- [ ] <a id="intervalindex-factorize-sort-false"></a>`pandas.IntervalIndex.factorize(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="intervalindex-factorize-sort-true"></a>`pandas.IntervalIndex.factorize(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="intervalindex-factorize-use-na-sentinel-false"></a>`pandas.IntervalIndex.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="intervalindex-factorize-use-na-sentinel-true"></a>`pandas.IntervalIndex.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-intervalindex-get-slice-bound"></a>

## [`pandas.IntervalIndex.get_slice_bound`](../../objects/pandas/IntervalIndex.md#intervalindex-get-slice-bound)

- [ ] <a id="intervalindex-get-slice-bound-side-left"></a>`pandas.IntervalIndex.get_slice_bound(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="intervalindex-get-slice-bound-side-right"></a>`pandas.IntervalIndex.get_slice_bound(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-intervalindex-infer-objects"></a>

## [`pandas.IntervalIndex.infer_objects`](../../objects/pandas/IntervalIndex.md#intervalindex-infer-objects)

- [ ] <a id="intervalindex-infer-objects-copy-false"></a>`pandas.IntervalIndex.infer_objects(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="intervalindex-infer-objects-copy-true"></a>`pandas.IntervalIndex.infer_objects(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-intervalindex-intersection"></a>

## [`pandas.IntervalIndex.intersection`](../../objects/pandas/IntervalIndex.md#intervalindex-intersection)

- [ ] <a id="intervalindex-intersection-sort-false"></a>`pandas.IntervalIndex.intersection(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="intervalindex-intersection-sort-true"></a>`pandas.IntervalIndex.intersection(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-intervalindex-join"></a>

## [`pandas.IntervalIndex.join`](../../objects/pandas/IntervalIndex.md#intervalindex-join)

- [ ] <a id="intervalindex-join-how-inner"></a>`pandas.IntervalIndex.join(how='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="intervalindex-join-how-left"></a>`pandas.IntervalIndex.join(how='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="intervalindex-join-how-outer"></a>`pandas.IntervalIndex.join(how='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="intervalindex-join-how-right"></a>`pandas.IntervalIndex.join(how='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="intervalindex-join-return-indexers-false"></a>`pandas.IntervalIndex.join(return_indexers=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="intervalindex-join-return-indexers-true"></a>`pandas.IntervalIndex.join(return_indexers=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="intervalindex-join-sort-false"></a>`pandas.IntervalIndex.join(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="intervalindex-join-sort-true"></a>`pandas.IntervalIndex.join(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration

<a id="section-pandas-intervalindex-map"></a>

## [`pandas.IntervalIndex.map`](../../objects/pandas/IntervalIndex.md#intervalindex-map)

- [ ] <a id="intervalindex-map-na-action-ignore"></a>`pandas.IntervalIndex.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="intervalindex-map-na-action-none"></a>`pandas.IntervalIndex.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-intervalindex-max"></a>

## [`pandas.IntervalIndex.max`](../../objects/pandas/IntervalIndex.md#intervalindex-max)

- [ ] <a id="intervalindex-max-skipna-false"></a>`pandas.IntervalIndex.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="intervalindex-max-skipna-true"></a>`pandas.IntervalIndex.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-intervalindex-memory-usage"></a>

## [`pandas.IntervalIndex.memory_usage`](../../objects/pandas/IntervalIndex.md#intervalindex-memory-usage)

- [ ] <a id="intervalindex-memory-usage-deep-false"></a>`pandas.IntervalIndex.memory_usage(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="intervalindex-memory-usage-deep-true"></a>`pandas.IntervalIndex.memory_usage(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-intervalindex-min"></a>

## [`pandas.IntervalIndex.min`](../../objects/pandas/IntervalIndex.md#intervalindex-min)

- [ ] <a id="intervalindex-min-skipna-false"></a>`pandas.IntervalIndex.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="intervalindex-min-skipna-true"></a>`pandas.IntervalIndex.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-intervalindex-nunique"></a>

## [`pandas.IntervalIndex.nunique`](../../objects/pandas/IntervalIndex.md#intervalindex-nunique)

- [ ] <a id="intervalindex-nunique-dropna-false"></a>`pandas.IntervalIndex.nunique(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="intervalindex-nunique-dropna-true"></a>`pandas.IntervalIndex.nunique(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-intervalindex-ravel"></a>

## [`pandas.IntervalIndex.ravel`](../../objects/pandas/IntervalIndex.md#intervalindex-ravel)

- [ ] <a id="intervalindex-ravel-order-a"></a>`pandas.IntervalIndex.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="intervalindex-ravel-order-c"></a>`pandas.IntervalIndex.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="intervalindex-ravel-order-f"></a>`pandas.IntervalIndex.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="intervalindex-ravel-order-k"></a>`pandas.IntervalIndex.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring

<a id="section-pandas-intervalindex-reindex"></a>

## [`pandas.IntervalIndex.reindex`](../../objects/pandas/IntervalIndex.md#intervalindex-reindex)

- [ ] <a id="intervalindex-reindex-method-backfill"></a>`pandas.IntervalIndex.reindex(method='backfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="intervalindex-reindex-method-bfill"></a>`pandas.IntervalIndex.reindex(method='bfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="intervalindex-reindex-method-ffill"></a>`pandas.IntervalIndex.reindex(method='ffill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="intervalindex-reindex-method-nearest"></a>`pandas.IntervalIndex.reindex(method='nearest')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="intervalindex-reindex-method-pad"></a>`pandas.IntervalIndex.reindex(method='pad')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="intervalindex-reindex-method-none"></a>`pandas.IntervalIndex.reindex(method=None)` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation

<a id="section-pandas-intervalindex-rename"></a>

## [`pandas.IntervalIndex.rename`](../../objects/pandas/IntervalIndex.md#intervalindex-rename)

- [ ] <a id="intervalindex-rename-inplace-false"></a>`pandas.IntervalIndex.rename(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="intervalindex-rename-inplace-true"></a>`pandas.IntervalIndex.rename(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration

<a id="section-pandas-intervalindex-replace"></a>

## [`pandas.IntervalIndex.replace`](../../objects/pandas/IntervalIndex.md#intervalindex-replace)

- [ ] <a id="intervalindex-replace-regex-false"></a>`pandas.IntervalIndex.replace(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default
- [ ] <a id="intervalindex-replace-regex-true"></a>`pandas.IntervalIndex.replace(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default

<a id="section-pandas-intervalindex-searchsorted"></a>

## [`pandas.IntervalIndex.searchsorted`](../../objects/pandas/IntervalIndex.md#intervalindex-searchsorted)

- [ ] <a id="intervalindex-searchsorted-side-left"></a>`pandas.IntervalIndex.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration
- [ ] <a id="intervalindex-searchsorted-side-right"></a>`pandas.IntervalIndex.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration

<a id="section-pandas-intervalindex-set-names"></a>

## [`pandas.IntervalIndex.set_names`](../../objects/pandas/IntervalIndex.md#intervalindex-set-names)

- [ ] <a id="intervalindex-set-names-inplace-false"></a>`pandas.IntervalIndex.set_names(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="intervalindex-set-names-inplace-true"></a>`pandas.IntervalIndex.set_names(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration

<a id="section-pandas-intervalindex-sort-values"></a>

## [`pandas.IntervalIndex.sort_values`](../../objects/pandas/IntervalIndex.md#intervalindex-sort-values)

- [ ] <a id="intervalindex-sort-values-ascending-false"></a>`pandas.IntervalIndex.sort_values(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="intervalindex-sort-values-ascending-true"></a>`pandas.IntervalIndex.sort_values(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="intervalindex-sort-values-na-position-first"></a>`pandas.IntervalIndex.sort_values(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration
- [ ] <a id="intervalindex-sort-values-na-position-last"></a>`pandas.IntervalIndex.sort_values(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration
- [ ] <a id="intervalindex-sort-values-return-indexer-false"></a>`pandas.IntervalIndex.sort_values(return_indexer=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="intervalindex-sort-values-return-indexer-true"></a>`pandas.IntervalIndex.sort_values(return_indexer=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-intervalindex-sortlevel"></a>

## [`pandas.IntervalIndex.sortlevel`](../../objects/pandas/IntervalIndex.md#intervalindex-sortlevel)

- [ ] <a id="intervalindex-sortlevel-ascending-false"></a>`pandas.IntervalIndex.sortlevel(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="intervalindex-sortlevel-ascending-true"></a>`pandas.IntervalIndex.sortlevel(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="intervalindex-sortlevel-na-position-first"></a>`pandas.IntervalIndex.sortlevel(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="intervalindex-sortlevel-na-position-last"></a>`pandas.IntervalIndex.sortlevel(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="intervalindex-sortlevel-sort-remaining-false"></a>`pandas.IntervalIndex.sortlevel(sort_remaining=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="intervalindex-sortlevel-sort-remaining-none"></a>`pandas.IntervalIndex.sortlevel(sort_remaining=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="intervalindex-sortlevel-sort-remaining-true"></a>`pandas.IntervalIndex.sortlevel(sort_remaining=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-intervalindex-symmetric-difference"></a>

## [`pandas.IntervalIndex.symmetric_difference`](../../objects/pandas/IntervalIndex.md#intervalindex-symmetric-difference)

- [ ] <a id="intervalindex-symmetric-difference-sort-false"></a>`pandas.IntervalIndex.symmetric_difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="intervalindex-symmetric-difference-sort-none"></a>`pandas.IntervalIndex.symmetric_difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="intervalindex-symmetric-difference-sort-true"></a>`pandas.IntervalIndex.symmetric_difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-intervalindex-take"></a>

## [`pandas.IntervalIndex.take`](../../objects/pandas/IntervalIndex.md#intervalindex-take)

- [ ] <a id="intervalindex-take-allow-fill-false"></a>`pandas.IntervalIndex.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation
- [ ] <a id="intervalindex-take-allow-fill-true"></a>`pandas.IntervalIndex.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation
- [ ] <a id="intervalindex-take-axis-columns"></a>`pandas.IntervalIndex.take(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="intervalindex-take-axis-index"></a>`pandas.IntervalIndex.take(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="intervalindex-take-axis-rows"></a>`pandas.IntervalIndex.take(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="intervalindex-take-axis-0"></a>`pandas.IntervalIndex.take(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring

<a id="section-pandas-intervalindex-to-frame"></a>

## [`pandas.IntervalIndex.to_frame`](../../objects/pandas/IntervalIndex.md#intervalindex-to-frame)

- [ ] <a id="intervalindex-to-frame-index-false"></a>`pandas.IntervalIndex.to_frame(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="intervalindex-to-frame-index-true"></a>`pandas.IntervalIndex.to_frame(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default

<a id="section-pandas-intervalindex-to-numpy"></a>

## [`pandas.IntervalIndex.to_numpy`](../../objects/pandas/IntervalIndex.md#intervalindex-to-numpy)

- [ ] <a id="intervalindex-to-numpy-copy-false"></a>`pandas.IntervalIndex.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="intervalindex-to-numpy-copy-true"></a>`pandas.IntervalIndex.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-intervalindex-union"></a>

## [`pandas.IntervalIndex.union`](../../objects/pandas/IntervalIndex.md#intervalindex-union)

- [ ] <a id="intervalindex-union-sort-false"></a>`pandas.IntervalIndex.union(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="intervalindex-union-sort-none"></a>`pandas.IntervalIndex.union(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="intervalindex-union-sort-true"></a>`pandas.IntervalIndex.union(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-intervalindex-value-counts"></a>

## [`pandas.IntervalIndex.value_counts`](../../objects/pandas/IntervalIndex.md#intervalindex-value-counts)

- [ ] <a id="intervalindex-value-counts-ascending-false"></a>`pandas.IntervalIndex.value_counts(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="intervalindex-value-counts-ascending-true"></a>`pandas.IntervalIndex.value_counts(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="intervalindex-value-counts-dropna-false"></a>`pandas.IntervalIndex.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="intervalindex-value-counts-dropna-true"></a>`pandas.IntervalIndex.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="intervalindex-value-counts-normalize-false"></a>`pandas.IntervalIndex.value_counts(normalize=False)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default
- [ ] <a id="intervalindex-value-counts-normalize-true"></a>`pandas.IntervalIndex.value_counts(normalize=True)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default
- [ ] <a id="intervalindex-value-counts-sort-false"></a>`pandas.IntervalIndex.value_counts(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="intervalindex-value-counts-sort-true"></a>`pandas.IntervalIndex.value_counts(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-intervalindex-where"></a>

## [`pandas.IntervalIndex.where`](../../objects/pandas/IntervalIndex.md#intervalindex-where)

- [ ] <a id="intervalindex-where-cond-false"></a>`pandas.IntervalIndex.where(cond=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="intervalindex-where-cond-true"></a>`pandas.IntervalIndex.where(cond=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-multiindex-array-wrap"></a>

## [`pandas.MultiIndex.__array_wrap__`](../../objects/pandas/MultiIndex.md#multiindex-array-wrap)

- [ ] <a id="multiindex-array-wrap-return-scalar-false"></a>`pandas.MultiIndex.__array_wrap__(return_scalar=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="multiindex-array-wrap-return-scalar-true"></a>`pandas.MultiIndex.__array_wrap__(return_scalar=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-multiindex-argmax"></a>

## [`pandas.MultiIndex.argmax`](../../objects/pandas/MultiIndex.md#multiindex-argmax)

- [ ] <a id="multiindex-argmax-skipna-false"></a>`pandas.MultiIndex.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="multiindex-argmax-skipna-true"></a>`pandas.MultiIndex.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-multiindex-argmin"></a>

## [`pandas.MultiIndex.argmin`](../../objects/pandas/MultiIndex.md#multiindex-argmin)

- [ ] <a id="multiindex-argmin-skipna-false"></a>`pandas.MultiIndex.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="multiindex-argmin-skipna-true"></a>`pandas.MultiIndex.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-multiindex-argsort"></a>

## [`pandas.MultiIndex.argsort`](../../objects/pandas/MultiIndex.md#multiindex-argsort)

- [ ] <a id="multiindex-argsort-na-position-first"></a>`pandas.MultiIndex.argsort(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="multiindex-argsort-na-position-last"></a>`pandas.MultiIndex.argsort(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation

<a id="section-pandas-multiindex-astype"></a>

## [`pandas.MultiIndex.astype`](../../objects/pandas/MultiIndex.md#multiindex-astype)

- [ ] <a id="multiindex-astype-copy-false"></a>`pandas.MultiIndex.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="multiindex-astype-copy-true"></a>`pandas.MultiIndex.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-multiindex-difference"></a>

## [`pandas.MultiIndex.difference`](../../objects/pandas/MultiIndex.md#multiindex-difference)

- [ ] <a id="multiindex-difference-sort-false"></a>`pandas.MultiIndex.difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="multiindex-difference-sort-none"></a>`pandas.MultiIndex.difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="multiindex-difference-sort-true"></a>`pandas.MultiIndex.difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-multiindex-drop-duplicates"></a>

## [`pandas.MultiIndex.drop_duplicates`](../../objects/pandas/MultiIndex.md#multiindex-drop-duplicates)

- [ ] <a id="multiindex-drop-duplicates-keep-first"></a>`pandas.MultiIndex.drop_duplicates(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="multiindex-drop-duplicates-keep-last"></a>`pandas.MultiIndex.drop_duplicates(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="multiindex-drop-duplicates-keep-false"></a>`pandas.MultiIndex.drop_duplicates(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-multiindex-dropna"></a>

## [`pandas.MultiIndex.dropna`](../../objects/pandas/MultiIndex.md#multiindex-dropna)

- [ ] <a id="multiindex-dropna-how-all"></a>`pandas.MultiIndex.dropna(how='all')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="multiindex-dropna-how-any"></a>`pandas.MultiIndex.dropna(how='any')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation

<a id="section-pandas-multiindex-duplicated"></a>

## [`pandas.MultiIndex.duplicated`](../../objects/pandas/MultiIndex.md#multiindex-duplicated)

- [ ] <a id="multiindex-duplicated-keep-first"></a>`pandas.MultiIndex.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="multiindex-duplicated-keep-last"></a>`pandas.MultiIndex.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="multiindex-duplicated-keep-false"></a>`pandas.MultiIndex.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-multiindex-factorize"></a>

## [`pandas.MultiIndex.factorize`](../../objects/pandas/MultiIndex.md#multiindex-factorize)

- [ ] <a id="multiindex-factorize-sort-false"></a>`pandas.MultiIndex.factorize(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="multiindex-factorize-sort-true"></a>`pandas.MultiIndex.factorize(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="multiindex-factorize-use-na-sentinel-false"></a>`pandas.MultiIndex.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="multiindex-factorize-use-na-sentinel-true"></a>`pandas.MultiIndex.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-multiindex-get-slice-bound"></a>

## [`pandas.MultiIndex.get_slice_bound`](../../objects/pandas/MultiIndex.md#multiindex-get-slice-bound)

- [ ] <a id="multiindex-get-slice-bound-side-left"></a>`pandas.MultiIndex.get_slice_bound(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="multiindex-get-slice-bound-side-right"></a>`pandas.MultiIndex.get_slice_bound(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-multiindex-infer-objects"></a>

## [`pandas.MultiIndex.infer_objects`](../../objects/pandas/MultiIndex.md#multiindex-infer-objects)

- [ ] <a id="multiindex-infer-objects-copy-false"></a>`pandas.MultiIndex.infer_objects(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="multiindex-infer-objects-copy-true"></a>`pandas.MultiIndex.infer_objects(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-multiindex-intersection"></a>

## [`pandas.MultiIndex.intersection`](../../objects/pandas/MultiIndex.md#multiindex-intersection)

- [ ] <a id="multiindex-intersection-sort-false"></a>`pandas.MultiIndex.intersection(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="multiindex-intersection-sort-true"></a>`pandas.MultiIndex.intersection(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-multiindex-join"></a>

## [`pandas.MultiIndex.join`](../../objects/pandas/MultiIndex.md#multiindex-join)

- [ ] <a id="multiindex-join-how-inner"></a>`pandas.MultiIndex.join(how='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="multiindex-join-how-left"></a>`pandas.MultiIndex.join(how='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="multiindex-join-how-outer"></a>`pandas.MultiIndex.join(how='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="multiindex-join-how-right"></a>`pandas.MultiIndex.join(how='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="multiindex-join-return-indexers-false"></a>`pandas.MultiIndex.join(return_indexers=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="multiindex-join-return-indexers-true"></a>`pandas.MultiIndex.join(return_indexers=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="multiindex-join-sort-false"></a>`pandas.MultiIndex.join(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="multiindex-join-sort-true"></a>`pandas.MultiIndex.join(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration

<a id="section-pandas-multiindex-map"></a>

## [`pandas.MultiIndex.map`](../../objects/pandas/MultiIndex.md#multiindex-map)

- [ ] <a id="multiindex-map-na-action-ignore"></a>`pandas.MultiIndex.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="multiindex-map-na-action-none"></a>`pandas.MultiIndex.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-multiindex-max"></a>

## [`pandas.MultiIndex.max`](../../objects/pandas/MultiIndex.md#multiindex-max)

- [ ] <a id="multiindex-max-skipna-false"></a>`pandas.MultiIndex.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="multiindex-max-skipna-true"></a>`pandas.MultiIndex.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-multiindex-memory-usage"></a>

## [`pandas.MultiIndex.memory_usage`](../../objects/pandas/MultiIndex.md#multiindex-memory-usage)

- [ ] <a id="multiindex-memory-usage-deep-false"></a>`pandas.MultiIndex.memory_usage(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="multiindex-memory-usage-deep-true"></a>`pandas.MultiIndex.memory_usage(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-multiindex-min"></a>

## [`pandas.MultiIndex.min`](../../objects/pandas/MultiIndex.md#multiindex-min)

- [ ] <a id="multiindex-min-skipna-false"></a>`pandas.MultiIndex.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="multiindex-min-skipna-true"></a>`pandas.MultiIndex.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-multiindex-nunique"></a>

## [`pandas.MultiIndex.nunique`](../../objects/pandas/MultiIndex.md#multiindex-nunique)

- [ ] <a id="multiindex-nunique-dropna-false"></a>`pandas.MultiIndex.nunique(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="multiindex-nunique-dropna-true"></a>`pandas.MultiIndex.nunique(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-multiindex-ravel"></a>

## [`pandas.MultiIndex.ravel`](../../objects/pandas/MultiIndex.md#multiindex-ravel)

- [ ] <a id="multiindex-ravel-order-a"></a>`pandas.MultiIndex.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="multiindex-ravel-order-c"></a>`pandas.MultiIndex.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="multiindex-ravel-order-f"></a>`pandas.MultiIndex.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="multiindex-ravel-order-k"></a>`pandas.MultiIndex.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring

<a id="section-pandas-multiindex-reindex"></a>

## [`pandas.MultiIndex.reindex`](../../objects/pandas/MultiIndex.md#multiindex-reindex)

- [ ] <a id="multiindex-reindex-method-backfill"></a>`pandas.MultiIndex.reindex(method='backfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="multiindex-reindex-method-bfill"></a>`pandas.MultiIndex.reindex(method='bfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="multiindex-reindex-method-ffill"></a>`pandas.MultiIndex.reindex(method='ffill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="multiindex-reindex-method-nearest"></a>`pandas.MultiIndex.reindex(method='nearest')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="multiindex-reindex-method-pad"></a>`pandas.MultiIndex.reindex(method='pad')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="multiindex-reindex-method-none"></a>`pandas.MultiIndex.reindex(method=None)` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation

<a id="section-pandas-multiindex-rename"></a>

## [`pandas.MultiIndex.rename`](../../objects/pandas/MultiIndex.md#multiindex-rename)

- [ ] <a id="multiindex-rename-inplace-false"></a>`pandas.MultiIndex.rename(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default
- [ ] <a id="multiindex-rename-inplace-true"></a>`pandas.MultiIndex.rename(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default

<a id="section-pandas-multiindex-replace"></a>

## [`pandas.MultiIndex.replace`](../../objects/pandas/MultiIndex.md#multiindex-replace)

- [ ] <a id="multiindex-replace-regex-false"></a>`pandas.MultiIndex.replace(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default
- [ ] <a id="multiindex-replace-regex-true"></a>`pandas.MultiIndex.replace(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default

<a id="section-pandas-multiindex-searchsorted"></a>

## [`pandas.MultiIndex.searchsorted`](../../objects/pandas/MultiIndex.md#multiindex-searchsorted)

- [ ] <a id="multiindex-searchsorted-side-left"></a>`pandas.MultiIndex.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration
- [ ] <a id="multiindex-searchsorted-side-right"></a>`pandas.MultiIndex.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration

<a id="section-pandas-multiindex-set-names"></a>

## [`pandas.MultiIndex.set_names`](../../objects/pandas/MultiIndex.md#multiindex-set-names)

- [ ] <a id="multiindex-set-names-inplace-false"></a>`pandas.MultiIndex.set_names(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="multiindex-set-names-inplace-true"></a>`pandas.MultiIndex.set_names(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration

<a id="section-pandas-multiindex-sort-values"></a>

## [`pandas.MultiIndex.sort_values`](../../objects/pandas/MultiIndex.md#multiindex-sort-values)

- [ ] <a id="multiindex-sort-values-ascending-false"></a>`pandas.MultiIndex.sort_values(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="multiindex-sort-values-ascending-true"></a>`pandas.MultiIndex.sort_values(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="multiindex-sort-values-na-position-first"></a>`pandas.MultiIndex.sort_values(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration
- [ ] <a id="multiindex-sort-values-na-position-last"></a>`pandas.MultiIndex.sort_values(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration
- [ ] <a id="multiindex-sort-values-return-indexer-false"></a>`pandas.MultiIndex.sort_values(return_indexer=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="multiindex-sort-values-return-indexer-true"></a>`pandas.MultiIndex.sort_values(return_indexer=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-multiindex-symmetric-difference"></a>

## [`pandas.MultiIndex.symmetric_difference`](../../objects/pandas/MultiIndex.md#multiindex-symmetric-difference)

- [ ] <a id="multiindex-symmetric-difference-sort-false"></a>`pandas.MultiIndex.symmetric_difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="multiindex-symmetric-difference-sort-none"></a>`pandas.MultiIndex.symmetric_difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="multiindex-symmetric-difference-sort-true"></a>`pandas.MultiIndex.symmetric_difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-multiindex-take"></a>

## [`pandas.MultiIndex.take`](../../objects/pandas/MultiIndex.md#multiindex-take)

- [ ] <a id="multiindex-take-allow-fill-false"></a>`pandas.MultiIndex.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation
- [ ] <a id="multiindex-take-allow-fill-true"></a>`pandas.MultiIndex.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation
- [ ] <a id="multiindex-take-axis-columns"></a>`pandas.MultiIndex.take(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="multiindex-take-axis-index"></a>`pandas.MultiIndex.take(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="multiindex-take-axis-rows"></a>`pandas.MultiIndex.take(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="multiindex-take-axis-0"></a>`pandas.MultiIndex.take(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring

<a id="section-pandas-multiindex-to-numpy"></a>

## [`pandas.MultiIndex.to_numpy`](../../objects/pandas/MultiIndex.md#multiindex-to-numpy)

- [ ] <a id="multiindex-to-numpy-copy-false"></a>`pandas.MultiIndex.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="multiindex-to-numpy-copy-true"></a>`pandas.MultiIndex.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-multiindex-union"></a>

## [`pandas.MultiIndex.union`](../../objects/pandas/MultiIndex.md#multiindex-union)

- [ ] <a id="multiindex-union-sort-false"></a>`pandas.MultiIndex.union(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="multiindex-union-sort-none"></a>`pandas.MultiIndex.union(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="multiindex-union-sort-true"></a>`pandas.MultiIndex.union(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-multiindex-value-counts"></a>

## [`pandas.MultiIndex.value_counts`](../../objects/pandas/MultiIndex.md#multiindex-value-counts)

- [ ] <a id="multiindex-value-counts-ascending-false"></a>`pandas.MultiIndex.value_counts(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="multiindex-value-counts-ascending-true"></a>`pandas.MultiIndex.value_counts(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="multiindex-value-counts-dropna-false"></a>`pandas.MultiIndex.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="multiindex-value-counts-dropna-true"></a>`pandas.MultiIndex.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="multiindex-value-counts-normalize-false"></a>`pandas.MultiIndex.value_counts(normalize=False)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default
- [ ] <a id="multiindex-value-counts-normalize-true"></a>`pandas.MultiIndex.value_counts(normalize=True)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default
- [ ] <a id="multiindex-value-counts-sort-false"></a>`pandas.MultiIndex.value_counts(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="multiindex-value-counts-sort-true"></a>`pandas.MultiIndex.value_counts(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-multiindex-where"></a>

## [`pandas.MultiIndex.where`](../../objects/pandas/MultiIndex.md#multiindex-where)

- [ ] <a id="multiindex-where-cond-false"></a>`pandas.MultiIndex.where(cond=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="multiindex-where-cond-true"></a>`pandas.MultiIndex.where(cond=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-periodindex-array"></a>

## [`pandas.PeriodIndex.__array__`](../../objects/pandas/PeriodIndex.md#periodindex-array)

- [ ] <a id="periodindex-array-copy-false"></a>`pandas.PeriodIndex.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="periodindex-array-copy-none"></a>`pandas.PeriodIndex.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="periodindex-array-copy-true"></a>`pandas.PeriodIndex.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-periodindex-array-wrap"></a>

## [`pandas.PeriodIndex.__array_wrap__`](../../objects/pandas/PeriodIndex.md#periodindex-array-wrap)

- [ ] <a id="periodindex-array-wrap-return-scalar-false"></a>`pandas.PeriodIndex.__array_wrap__(return_scalar=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="periodindex-array-wrap-return-scalar-true"></a>`pandas.PeriodIndex.__array_wrap__(return_scalar=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-periodindex-argmax"></a>

## [`pandas.PeriodIndex.argmax`](../../objects/pandas/PeriodIndex.md#periodindex-argmax)

- [ ] <a id="periodindex-argmax-skipna-false"></a>`pandas.PeriodIndex.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="periodindex-argmax-skipna-true"></a>`pandas.PeriodIndex.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-periodindex-argmin"></a>

## [`pandas.PeriodIndex.argmin`](../../objects/pandas/PeriodIndex.md#periodindex-argmin)

- [ ] <a id="periodindex-argmin-skipna-false"></a>`pandas.PeriodIndex.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="periodindex-argmin-skipna-true"></a>`pandas.PeriodIndex.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-periodindex-astype"></a>

## [`pandas.PeriodIndex.astype`](../../objects/pandas/PeriodIndex.md#periodindex-astype)

- [ ] <a id="periodindex-astype-copy-false"></a>`pandas.PeriodIndex.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="periodindex-astype-copy-true"></a>`pandas.PeriodIndex.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-periodindex-copy"></a>

## [`pandas.PeriodIndex.copy`](../../objects/pandas/PeriodIndex.md#periodindex-copy-2)

- [ ] <a id="periodindex-copy-deep-false"></a>`pandas.PeriodIndex.copy(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="periodindex-copy-deep-true"></a>`pandas.PeriodIndex.copy(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-periodindex-difference"></a>

## [`pandas.PeriodIndex.difference`](../../objects/pandas/PeriodIndex.md#periodindex-difference)

- [ ] <a id="periodindex-difference-sort-false"></a>`pandas.PeriodIndex.difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="periodindex-difference-sort-none"></a>`pandas.PeriodIndex.difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="periodindex-difference-sort-true"></a>`pandas.PeriodIndex.difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-periodindex-drop"></a>

## [`pandas.PeriodIndex.drop`](../../objects/pandas/PeriodIndex.md#periodindex-drop)

- [ ] <a id="periodindex-drop-errors-ignore"></a>`pandas.PeriodIndex.drop(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="periodindex-drop-errors-raise"></a>`pandas.PeriodIndex.drop(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation

<a id="section-pandas-periodindex-drop-duplicates"></a>

## [`pandas.PeriodIndex.drop_duplicates`](../../objects/pandas/PeriodIndex.md#periodindex-drop-duplicates)

- [ ] <a id="periodindex-drop-duplicates-keep-first"></a>`pandas.PeriodIndex.drop_duplicates(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="periodindex-drop-duplicates-keep-last"></a>`pandas.PeriodIndex.drop_duplicates(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="periodindex-drop-duplicates-keep-false"></a>`pandas.PeriodIndex.drop_duplicates(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-periodindex-dropna"></a>

## [`pandas.PeriodIndex.dropna`](../../objects/pandas/PeriodIndex.md#periodindex-dropna)

- [ ] <a id="periodindex-dropna-how-all"></a>`pandas.PeriodIndex.dropna(how='all')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="periodindex-dropna-how-any"></a>`pandas.PeriodIndex.dropna(how='any')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation

<a id="section-pandas-periodindex-duplicated"></a>

## [`pandas.PeriodIndex.duplicated`](../../objects/pandas/PeriodIndex.md#periodindex-duplicated)

- [ ] <a id="periodindex-duplicated-keep-first"></a>`pandas.PeriodIndex.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="periodindex-duplicated-keep-last"></a>`pandas.PeriodIndex.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="periodindex-duplicated-keep-false"></a>`pandas.PeriodIndex.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-periodindex-factorize"></a>

## [`pandas.PeriodIndex.factorize`](../../objects/pandas/PeriodIndex.md#periodindex-factorize)

- [ ] <a id="periodindex-factorize-sort-false"></a>`pandas.PeriodIndex.factorize(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="periodindex-factorize-sort-true"></a>`pandas.PeriodIndex.factorize(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="periodindex-factorize-use-na-sentinel-false"></a>`pandas.PeriodIndex.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="periodindex-factorize-use-na-sentinel-true"></a>`pandas.PeriodIndex.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-periodindex-get-indexer"></a>

## [`pandas.PeriodIndex.get_indexer`](../../objects/pandas/PeriodIndex.md#periodindex-get-indexer)

- [ ] <a id="periodindex-get-indexer-method-backfill"></a>`pandas.PeriodIndex.get_indexer(method='backfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="periodindex-get-indexer-method-bfill"></a>`pandas.PeriodIndex.get_indexer(method='bfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="periodindex-get-indexer-method-ffill"></a>`pandas.PeriodIndex.get_indexer(method='ffill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="periodindex-get-indexer-method-nearest"></a>`pandas.PeriodIndex.get_indexer(method='nearest')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="periodindex-get-indexer-method-pad"></a>`pandas.PeriodIndex.get_indexer(method='pad')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="periodindex-get-indexer-method-none"></a>`pandas.PeriodIndex.get_indexer(method=None)` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation

<a id="section-pandas-periodindex-get-slice-bound"></a>

## [`pandas.PeriodIndex.get_slice_bound`](../../objects/pandas/PeriodIndex.md#periodindex-get-slice-bound)

- [ ] <a id="periodindex-get-slice-bound-side-left"></a>`pandas.PeriodIndex.get_slice_bound(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="periodindex-get-slice-bound-side-right"></a>`pandas.PeriodIndex.get_slice_bound(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-periodindex-infer-objects"></a>

## [`pandas.PeriodIndex.infer_objects`](../../objects/pandas/PeriodIndex.md#periodindex-infer-objects)

- [ ] <a id="periodindex-infer-objects-copy-false"></a>`pandas.PeriodIndex.infer_objects(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="periodindex-infer-objects-copy-true"></a>`pandas.PeriodIndex.infer_objects(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-periodindex-intersection"></a>

## [`pandas.PeriodIndex.intersection`](../../objects/pandas/PeriodIndex.md#periodindex-intersection)

- [ ] <a id="periodindex-intersection-sort-false"></a>`pandas.PeriodIndex.intersection(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="periodindex-intersection-sort-true"></a>`pandas.PeriodIndex.intersection(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-periodindex-join"></a>

## [`pandas.PeriodIndex.join`](../../objects/pandas/PeriodIndex.md#periodindex-join)

- [ ] <a id="periodindex-join-how-inner"></a>`pandas.PeriodIndex.join(how='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="periodindex-join-how-left"></a>`pandas.PeriodIndex.join(how='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="periodindex-join-how-outer"></a>`pandas.PeriodIndex.join(how='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="periodindex-join-how-right"></a>`pandas.PeriodIndex.join(how='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="periodindex-join-return-indexers-false"></a>`pandas.PeriodIndex.join(return_indexers=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="periodindex-join-return-indexers-true"></a>`pandas.PeriodIndex.join(return_indexers=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="periodindex-join-sort-false"></a>`pandas.PeriodIndex.join(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="periodindex-join-sort-true"></a>`pandas.PeriodIndex.join(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration

<a id="section-pandas-periodindex-map"></a>

## [`pandas.PeriodIndex.map`](../../objects/pandas/PeriodIndex.md#periodindex-map)

- [ ] <a id="periodindex-map-na-action-ignore"></a>`pandas.PeriodIndex.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="periodindex-map-na-action-none"></a>`pandas.PeriodIndex.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-periodindex-max"></a>

## [`pandas.PeriodIndex.max`](../../objects/pandas/PeriodIndex.md#periodindex-max)

- [ ] <a id="periodindex-max-skipna-false"></a>`pandas.PeriodIndex.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="periodindex-max-skipna-true"></a>`pandas.PeriodIndex.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-periodindex-mean"></a>

## [`pandas.PeriodIndex.mean`](../../objects/pandas/PeriodIndex.md#periodindex-mean)

- [ ] <a id="periodindex-mean-skipna-false"></a>`pandas.PeriodIndex.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="periodindex-mean-skipna-true"></a>`pandas.PeriodIndex.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-periodindex-memory-usage"></a>

## [`pandas.PeriodIndex.memory_usage`](../../objects/pandas/PeriodIndex.md#periodindex-memory-usage)

- [ ] <a id="periodindex-memory-usage-deep-false"></a>`pandas.PeriodIndex.memory_usage(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="periodindex-memory-usage-deep-true"></a>`pandas.PeriodIndex.memory_usage(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-periodindex-min"></a>

## [`pandas.PeriodIndex.min`](../../objects/pandas/PeriodIndex.md#periodindex-min)

- [ ] <a id="periodindex-min-skipna-false"></a>`pandas.PeriodIndex.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="periodindex-min-skipna-true"></a>`pandas.PeriodIndex.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-periodindex-nunique"></a>

## [`pandas.PeriodIndex.nunique`](../../objects/pandas/PeriodIndex.md#periodindex-nunique)

- [ ] <a id="periodindex-nunique-dropna-false"></a>`pandas.PeriodIndex.nunique(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="periodindex-nunique-dropna-true"></a>`pandas.PeriodIndex.nunique(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-periodindex-ravel"></a>

## [`pandas.PeriodIndex.ravel`](../../objects/pandas/PeriodIndex.md#periodindex-ravel)

- [ ] <a id="periodindex-ravel-order-a"></a>`pandas.PeriodIndex.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="periodindex-ravel-order-c"></a>`pandas.PeriodIndex.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="periodindex-ravel-order-f"></a>`pandas.PeriodIndex.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="periodindex-ravel-order-k"></a>`pandas.PeriodIndex.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring

<a id="section-pandas-periodindex-reindex"></a>

## [`pandas.PeriodIndex.reindex`](../../objects/pandas/PeriodIndex.md#periodindex-reindex)

- [ ] <a id="periodindex-reindex-method-backfill"></a>`pandas.PeriodIndex.reindex(method='backfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="periodindex-reindex-method-bfill"></a>`pandas.PeriodIndex.reindex(method='bfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="periodindex-reindex-method-ffill"></a>`pandas.PeriodIndex.reindex(method='ffill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="periodindex-reindex-method-nearest"></a>`pandas.PeriodIndex.reindex(method='nearest')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="periodindex-reindex-method-pad"></a>`pandas.PeriodIndex.reindex(method='pad')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="periodindex-reindex-method-none"></a>`pandas.PeriodIndex.reindex(method=None)` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation

<a id="section-pandas-periodindex-rename"></a>

## [`pandas.PeriodIndex.rename`](../../objects/pandas/PeriodIndex.md#periodindex-rename)

- [ ] <a id="periodindex-rename-inplace-false"></a>`pandas.PeriodIndex.rename(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="periodindex-rename-inplace-true"></a>`pandas.PeriodIndex.rename(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration

<a id="section-pandas-periodindex-replace"></a>

## [`pandas.PeriodIndex.replace`](../../objects/pandas/PeriodIndex.md#periodindex-replace)

- [ ] <a id="periodindex-replace-regex-false"></a>`pandas.PeriodIndex.replace(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default
- [ ] <a id="periodindex-replace-regex-true"></a>`pandas.PeriodIndex.replace(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default

<a id="section-pandas-periodindex-searchsorted"></a>

## [`pandas.PeriodIndex.searchsorted`](../../objects/pandas/PeriodIndex.md#periodindex-searchsorted)

- [ ] <a id="periodindex-searchsorted-side-left"></a>`pandas.PeriodIndex.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration
- [ ] <a id="periodindex-searchsorted-side-right"></a>`pandas.PeriodIndex.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration

<a id="section-pandas-periodindex-set-names"></a>

## [`pandas.PeriodIndex.set_names`](../../objects/pandas/PeriodIndex.md#periodindex-set-names)

- [ ] <a id="periodindex-set-names-inplace-false"></a>`pandas.PeriodIndex.set_names(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="periodindex-set-names-inplace-true"></a>`pandas.PeriodIndex.set_names(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration

<a id="section-pandas-periodindex-sort-values"></a>

## [`pandas.PeriodIndex.sort_values`](../../objects/pandas/PeriodIndex.md#periodindex-sort-values)

- [ ] <a id="periodindex-sort-values-ascending-false"></a>`pandas.PeriodIndex.sort_values(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="periodindex-sort-values-ascending-true"></a>`pandas.PeriodIndex.sort_values(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="periodindex-sort-values-na-position-first"></a>`pandas.PeriodIndex.sort_values(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration
- [ ] <a id="periodindex-sort-values-na-position-last"></a>`pandas.PeriodIndex.sort_values(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration
- [ ] <a id="periodindex-sort-values-return-indexer-false"></a>`pandas.PeriodIndex.sort_values(return_indexer=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="periodindex-sort-values-return-indexer-true"></a>`pandas.PeriodIndex.sort_values(return_indexer=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-periodindex-sortlevel"></a>

## [`pandas.PeriodIndex.sortlevel`](../../objects/pandas/PeriodIndex.md#periodindex-sortlevel)

- [ ] <a id="periodindex-sortlevel-ascending-false"></a>`pandas.PeriodIndex.sortlevel(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="periodindex-sortlevel-ascending-true"></a>`pandas.PeriodIndex.sortlevel(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="periodindex-sortlevel-na-position-first"></a>`pandas.PeriodIndex.sortlevel(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="periodindex-sortlevel-na-position-last"></a>`pandas.PeriodIndex.sortlevel(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="periodindex-sortlevel-sort-remaining-false"></a>`pandas.PeriodIndex.sortlevel(sort_remaining=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="periodindex-sortlevel-sort-remaining-none"></a>`pandas.PeriodIndex.sortlevel(sort_remaining=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="periodindex-sortlevel-sort-remaining-true"></a>`pandas.PeriodIndex.sortlevel(sort_remaining=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-periodindex-symmetric-difference"></a>

## [`pandas.PeriodIndex.symmetric_difference`](../../objects/pandas/PeriodIndex.md#periodindex-symmetric-difference)

- [ ] <a id="periodindex-symmetric-difference-sort-false"></a>`pandas.PeriodIndex.symmetric_difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="periodindex-symmetric-difference-sort-none"></a>`pandas.PeriodIndex.symmetric_difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="periodindex-symmetric-difference-sort-true"></a>`pandas.PeriodIndex.symmetric_difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-periodindex-take"></a>

## [`pandas.PeriodIndex.take`](../../objects/pandas/PeriodIndex.md#periodindex-take)

- [ ] <a id="periodindex-take-allow-fill-false"></a>`pandas.PeriodIndex.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation
- [ ] <a id="periodindex-take-allow-fill-true"></a>`pandas.PeriodIndex.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation
- [ ] <a id="periodindex-take-axis-columns"></a>`pandas.PeriodIndex.take(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="periodindex-take-axis-index"></a>`pandas.PeriodIndex.take(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="periodindex-take-axis-rows"></a>`pandas.PeriodIndex.take(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="periodindex-take-axis-0"></a>`pandas.PeriodIndex.take(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring

<a id="section-pandas-periodindex-to-frame"></a>

## [`pandas.PeriodIndex.to_frame`](../../objects/pandas/PeriodIndex.md#periodindex-to-frame)

- [ ] <a id="periodindex-to-frame-index-false"></a>`pandas.PeriodIndex.to_frame(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="periodindex-to-frame-index-true"></a>`pandas.PeriodIndex.to_frame(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default

<a id="section-pandas-periodindex-to-numpy"></a>

## [`pandas.PeriodIndex.to_numpy`](../../objects/pandas/PeriodIndex.md#periodindex-to-numpy)

- [ ] <a id="periodindex-to-numpy-copy-false"></a>`pandas.PeriodIndex.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="periodindex-to-numpy-copy-true"></a>`pandas.PeriodIndex.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-periodindex-union"></a>

## [`pandas.PeriodIndex.union`](../../objects/pandas/PeriodIndex.md#periodindex-union)

- [ ] <a id="periodindex-union-sort-false"></a>`pandas.PeriodIndex.union(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="periodindex-union-sort-none"></a>`pandas.PeriodIndex.union(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="periodindex-union-sort-true"></a>`pandas.PeriodIndex.union(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-periodindex-value-counts"></a>

## [`pandas.PeriodIndex.value_counts`](../../objects/pandas/PeriodIndex.md#periodindex-value-counts)

- [ ] <a id="periodindex-value-counts-ascending-false"></a>`pandas.PeriodIndex.value_counts(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="periodindex-value-counts-ascending-true"></a>`pandas.PeriodIndex.value_counts(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="periodindex-value-counts-dropna-false"></a>`pandas.PeriodIndex.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="periodindex-value-counts-dropna-true"></a>`pandas.PeriodIndex.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="periodindex-value-counts-normalize-false"></a>`pandas.PeriodIndex.value_counts(normalize=False)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default
- [ ] <a id="periodindex-value-counts-normalize-true"></a>`pandas.PeriodIndex.value_counts(normalize=True)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default
- [ ] <a id="periodindex-value-counts-sort-false"></a>`pandas.PeriodIndex.value_counts(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="periodindex-value-counts-sort-true"></a>`pandas.PeriodIndex.value_counts(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-periodindex-where"></a>

## [`pandas.PeriodIndex.where`](../../objects/pandas/PeriodIndex.md#periodindex-where)

- [ ] <a id="periodindex-where-cond-false"></a>`pandas.PeriodIndex.where(cond=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="periodindex-where-cond-true"></a>`pandas.PeriodIndex.where(cond=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-rangeindex-array"></a>

## [`pandas.RangeIndex.__array__`](../../objects/pandas/RangeIndex.md#rangeindex-array)

- [ ] <a id="rangeindex-array-copy-false"></a>`pandas.RangeIndex.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="rangeindex-array-copy-none"></a>`pandas.RangeIndex.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="rangeindex-array-copy-true"></a>`pandas.RangeIndex.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-rangeindex-array-wrap"></a>

## [`pandas.RangeIndex.__array_wrap__`](../../objects/pandas/RangeIndex.md#rangeindex-array-wrap)

- [ ] <a id="rangeindex-array-wrap-return-scalar-false"></a>`pandas.RangeIndex.__array_wrap__(return_scalar=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="rangeindex-array-wrap-return-scalar-true"></a>`pandas.RangeIndex.__array_wrap__(return_scalar=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-rangeindex-argmax"></a>

## [`pandas.RangeIndex.argmax`](../../objects/pandas/RangeIndex.md#rangeindex-argmax)

- [ ] <a id="rangeindex-argmax-skipna-false"></a>`pandas.RangeIndex.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="rangeindex-argmax-skipna-true"></a>`pandas.RangeIndex.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-rangeindex-argmin"></a>

## [`pandas.RangeIndex.argmin`](../../objects/pandas/RangeIndex.md#rangeindex-argmin)

- [ ] <a id="rangeindex-argmin-skipna-false"></a>`pandas.RangeIndex.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="rangeindex-argmin-skipna-true"></a>`pandas.RangeIndex.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-rangeindex-astype"></a>

## [`pandas.RangeIndex.astype`](../../objects/pandas/RangeIndex.md#rangeindex-astype)

- [ ] <a id="rangeindex-astype-copy-false"></a>`pandas.RangeIndex.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="rangeindex-astype-copy-true"></a>`pandas.RangeIndex.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-rangeindex-copy"></a>

## [`pandas.RangeIndex.copy`](../../objects/pandas/RangeIndex.md#rangeindex-copy-2)

- [ ] <a id="rangeindex-copy-deep-false"></a>`pandas.RangeIndex.copy(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="rangeindex-copy-deep-true"></a>`pandas.RangeIndex.copy(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-rangeindex-difference"></a>

## [`pandas.RangeIndex.difference`](../../objects/pandas/RangeIndex.md#rangeindex-difference)

- [ ] <a id="rangeindex-difference-sort-false"></a>`pandas.RangeIndex.difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="rangeindex-difference-sort-none"></a>`pandas.RangeIndex.difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="rangeindex-difference-sort-true"></a>`pandas.RangeIndex.difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-rangeindex-drop"></a>

## [`pandas.RangeIndex.drop`](../../objects/pandas/RangeIndex.md#rangeindex-drop)

- [ ] <a id="rangeindex-drop-errors-ignore"></a>`pandas.RangeIndex.drop(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="rangeindex-drop-errors-raise"></a>`pandas.RangeIndex.drop(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation

<a id="section-pandas-rangeindex-drop-duplicates"></a>

## [`pandas.RangeIndex.drop_duplicates`](../../objects/pandas/RangeIndex.md#rangeindex-drop-duplicates)

- [ ] <a id="rangeindex-drop-duplicates-keep-first"></a>`pandas.RangeIndex.drop_duplicates(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="rangeindex-drop-duplicates-keep-last"></a>`pandas.RangeIndex.drop_duplicates(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="rangeindex-drop-duplicates-keep-false"></a>`pandas.RangeIndex.drop_duplicates(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-rangeindex-dropna"></a>

## [`pandas.RangeIndex.dropna`](../../objects/pandas/RangeIndex.md#rangeindex-dropna)

- [ ] <a id="rangeindex-dropna-how-all"></a>`pandas.RangeIndex.dropna(how='all')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="rangeindex-dropna-how-any"></a>`pandas.RangeIndex.dropna(how='any')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation

<a id="section-pandas-rangeindex-duplicated"></a>

## [`pandas.RangeIndex.duplicated`](../../objects/pandas/RangeIndex.md#rangeindex-duplicated)

- [ ] <a id="rangeindex-duplicated-keep-first"></a>`pandas.RangeIndex.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="rangeindex-duplicated-keep-last"></a>`pandas.RangeIndex.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="rangeindex-duplicated-keep-false"></a>`pandas.RangeIndex.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-rangeindex-factorize"></a>

## [`pandas.RangeIndex.factorize`](../../objects/pandas/RangeIndex.md#rangeindex-factorize)

- [ ] <a id="rangeindex-factorize-sort-false"></a>`pandas.RangeIndex.factorize(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="rangeindex-factorize-sort-true"></a>`pandas.RangeIndex.factorize(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="rangeindex-factorize-use-na-sentinel-false"></a>`pandas.RangeIndex.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="rangeindex-factorize-use-na-sentinel-true"></a>`pandas.RangeIndex.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-rangeindex-get-indexer"></a>

## [`pandas.RangeIndex.get_indexer`](../../objects/pandas/RangeIndex.md#rangeindex-get-indexer)

- [ ] <a id="rangeindex-get-indexer-method-backfill"></a>`pandas.RangeIndex.get_indexer(method='backfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="rangeindex-get-indexer-method-bfill"></a>`pandas.RangeIndex.get_indexer(method='bfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="rangeindex-get-indexer-method-ffill"></a>`pandas.RangeIndex.get_indexer(method='ffill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="rangeindex-get-indexer-method-nearest"></a>`pandas.RangeIndex.get_indexer(method='nearest')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="rangeindex-get-indexer-method-pad"></a>`pandas.RangeIndex.get_indexer(method='pad')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="rangeindex-get-indexer-method-none"></a>`pandas.RangeIndex.get_indexer(method=None)` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation

<a id="section-pandas-rangeindex-get-slice-bound"></a>

## [`pandas.RangeIndex.get_slice_bound`](../../objects/pandas/RangeIndex.md#rangeindex-get-slice-bound)

- [ ] <a id="rangeindex-get-slice-bound-side-left"></a>`pandas.RangeIndex.get_slice_bound(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="rangeindex-get-slice-bound-side-right"></a>`pandas.RangeIndex.get_slice_bound(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-rangeindex-infer-objects"></a>

## [`pandas.RangeIndex.infer_objects`](../../objects/pandas/RangeIndex.md#rangeindex-infer-objects)

- [ ] <a id="rangeindex-infer-objects-copy-false"></a>`pandas.RangeIndex.infer_objects(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="rangeindex-infer-objects-copy-true"></a>`pandas.RangeIndex.infer_objects(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-rangeindex-intersection"></a>

## [`pandas.RangeIndex.intersection`](../../objects/pandas/RangeIndex.md#rangeindex-intersection)

- [ ] <a id="rangeindex-intersection-sort-false"></a>`pandas.RangeIndex.intersection(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="rangeindex-intersection-sort-true"></a>`pandas.RangeIndex.intersection(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-rangeindex-join"></a>

## [`pandas.RangeIndex.join`](../../objects/pandas/RangeIndex.md#rangeindex-join)

- [ ] <a id="rangeindex-join-how-inner"></a>`pandas.RangeIndex.join(how='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="rangeindex-join-how-left"></a>`pandas.RangeIndex.join(how='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="rangeindex-join-how-outer"></a>`pandas.RangeIndex.join(how='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="rangeindex-join-how-right"></a>`pandas.RangeIndex.join(how='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="rangeindex-join-return-indexers-false"></a>`pandas.RangeIndex.join(return_indexers=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="rangeindex-join-return-indexers-true"></a>`pandas.RangeIndex.join(return_indexers=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="rangeindex-join-sort-false"></a>`pandas.RangeIndex.join(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="rangeindex-join-sort-true"></a>`pandas.RangeIndex.join(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration

<a id="section-pandas-rangeindex-map"></a>

## [`pandas.RangeIndex.map`](../../objects/pandas/RangeIndex.md#rangeindex-map)

- [ ] <a id="rangeindex-map-na-action-ignore"></a>`pandas.RangeIndex.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="rangeindex-map-na-action-none"></a>`pandas.RangeIndex.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-rangeindex-max"></a>

## [`pandas.RangeIndex.max`](../../objects/pandas/RangeIndex.md#rangeindex-max)

- [ ] <a id="rangeindex-max-skipna-false"></a>`pandas.RangeIndex.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="rangeindex-max-skipna-true"></a>`pandas.RangeIndex.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-rangeindex-memory-usage"></a>

## [`pandas.RangeIndex.memory_usage`](../../objects/pandas/RangeIndex.md#rangeindex-memory-usage)

- [ ] <a id="rangeindex-memory-usage-deep-false"></a>`pandas.RangeIndex.memory_usage(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="rangeindex-memory-usage-deep-true"></a>`pandas.RangeIndex.memory_usage(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-rangeindex-min"></a>

## [`pandas.RangeIndex.min`](../../objects/pandas/RangeIndex.md#rangeindex-min)

- [ ] <a id="rangeindex-min-skipna-false"></a>`pandas.RangeIndex.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="rangeindex-min-skipna-true"></a>`pandas.RangeIndex.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-rangeindex-nunique"></a>

## [`pandas.RangeIndex.nunique`](../../objects/pandas/RangeIndex.md#rangeindex-nunique)

- [ ] <a id="rangeindex-nunique-dropna-false"></a>`pandas.RangeIndex.nunique(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="rangeindex-nunique-dropna-true"></a>`pandas.RangeIndex.nunique(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-rangeindex-ravel"></a>

## [`pandas.RangeIndex.ravel`](../../objects/pandas/RangeIndex.md#rangeindex-ravel)

- [ ] <a id="rangeindex-ravel-order-a"></a>`pandas.RangeIndex.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="rangeindex-ravel-order-c"></a>`pandas.RangeIndex.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="rangeindex-ravel-order-f"></a>`pandas.RangeIndex.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="rangeindex-ravel-order-k"></a>`pandas.RangeIndex.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring

<a id="section-pandas-rangeindex-reindex"></a>

## [`pandas.RangeIndex.reindex`](../../objects/pandas/RangeIndex.md#rangeindex-reindex)

- [ ] <a id="rangeindex-reindex-method-backfill"></a>`pandas.RangeIndex.reindex(method='backfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="rangeindex-reindex-method-bfill"></a>`pandas.RangeIndex.reindex(method='bfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="rangeindex-reindex-method-ffill"></a>`pandas.RangeIndex.reindex(method='ffill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="rangeindex-reindex-method-nearest"></a>`pandas.RangeIndex.reindex(method='nearest')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="rangeindex-reindex-method-pad"></a>`pandas.RangeIndex.reindex(method='pad')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="rangeindex-reindex-method-none"></a>`pandas.RangeIndex.reindex(method=None)` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation

<a id="section-pandas-rangeindex-rename"></a>

## [`pandas.RangeIndex.rename`](../../objects/pandas/RangeIndex.md#rangeindex-rename)

- [ ] <a id="rangeindex-rename-inplace-false"></a>`pandas.RangeIndex.rename(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="rangeindex-rename-inplace-true"></a>`pandas.RangeIndex.rename(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration

<a id="section-pandas-rangeindex-replace"></a>

## [`pandas.RangeIndex.replace`](../../objects/pandas/RangeIndex.md#rangeindex-replace)

- [ ] <a id="rangeindex-replace-regex-false"></a>`pandas.RangeIndex.replace(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default
- [ ] <a id="rangeindex-replace-regex-true"></a>`pandas.RangeIndex.replace(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default

<a id="section-pandas-rangeindex-searchsorted"></a>

## [`pandas.RangeIndex.searchsorted`](../../objects/pandas/RangeIndex.md#rangeindex-searchsorted)

- [ ] <a id="rangeindex-searchsorted-side-left"></a>`pandas.RangeIndex.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration
- [ ] <a id="rangeindex-searchsorted-side-right"></a>`pandas.RangeIndex.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration

<a id="section-pandas-rangeindex-set-names"></a>

## [`pandas.RangeIndex.set_names`](../../objects/pandas/RangeIndex.md#rangeindex-set-names)

- [ ] <a id="rangeindex-set-names-inplace-false"></a>`pandas.RangeIndex.set_names(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="rangeindex-set-names-inplace-true"></a>`pandas.RangeIndex.set_names(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration

<a id="section-pandas-rangeindex-sort-values"></a>

## [`pandas.RangeIndex.sort_values`](../../objects/pandas/RangeIndex.md#rangeindex-sort-values)

- [ ] <a id="rangeindex-sort-values-ascending-false"></a>`pandas.RangeIndex.sort_values(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="rangeindex-sort-values-ascending-true"></a>`pandas.RangeIndex.sort_values(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="rangeindex-sort-values-na-position-first"></a>`pandas.RangeIndex.sort_values(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration
- [ ] <a id="rangeindex-sort-values-na-position-last"></a>`pandas.RangeIndex.sort_values(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration
- [ ] <a id="rangeindex-sort-values-return-indexer-false"></a>`pandas.RangeIndex.sort_values(return_indexer=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="rangeindex-sort-values-return-indexer-true"></a>`pandas.RangeIndex.sort_values(return_indexer=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-rangeindex-sortlevel"></a>

## [`pandas.RangeIndex.sortlevel`](../../objects/pandas/RangeIndex.md#rangeindex-sortlevel)

- [ ] <a id="rangeindex-sortlevel-ascending-false"></a>`pandas.RangeIndex.sortlevel(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="rangeindex-sortlevel-ascending-true"></a>`pandas.RangeIndex.sortlevel(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="rangeindex-sortlevel-na-position-first"></a>`pandas.RangeIndex.sortlevel(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="rangeindex-sortlevel-na-position-last"></a>`pandas.RangeIndex.sortlevel(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="rangeindex-sortlevel-sort-remaining-false"></a>`pandas.RangeIndex.sortlevel(sort_remaining=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="rangeindex-sortlevel-sort-remaining-none"></a>`pandas.RangeIndex.sortlevel(sort_remaining=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="rangeindex-sortlevel-sort-remaining-true"></a>`pandas.RangeIndex.sortlevel(sort_remaining=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-rangeindex-symmetric-difference"></a>

## [`pandas.RangeIndex.symmetric_difference`](../../objects/pandas/RangeIndex.md#rangeindex-symmetric-difference)

- [ ] <a id="rangeindex-symmetric-difference-sort-false"></a>`pandas.RangeIndex.symmetric_difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="rangeindex-symmetric-difference-sort-none"></a>`pandas.RangeIndex.symmetric_difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="rangeindex-symmetric-difference-sort-true"></a>`pandas.RangeIndex.symmetric_difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-rangeindex-take"></a>

## [`pandas.RangeIndex.take`](../../objects/pandas/RangeIndex.md#rangeindex-take)

- [ ] <a id="rangeindex-take-allow-fill-false"></a>`pandas.RangeIndex.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation
- [ ] <a id="rangeindex-take-allow-fill-true"></a>`pandas.RangeIndex.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation
- [ ] <a id="rangeindex-take-axis-columns"></a>`pandas.RangeIndex.take(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="rangeindex-take-axis-index"></a>`pandas.RangeIndex.take(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="rangeindex-take-axis-rows"></a>`pandas.RangeIndex.take(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="rangeindex-take-axis-0"></a>`pandas.RangeIndex.take(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring

<a id="section-pandas-rangeindex-to-frame"></a>

## [`pandas.RangeIndex.to_frame`](../../objects/pandas/RangeIndex.md#rangeindex-to-frame)

- [ ] <a id="rangeindex-to-frame-index-false"></a>`pandas.RangeIndex.to_frame(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default
- [ ] <a id="rangeindex-to-frame-index-true"></a>`pandas.RangeIndex.to_frame(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default

<a id="section-pandas-rangeindex-to-numpy"></a>

## [`pandas.RangeIndex.to_numpy`](../../objects/pandas/RangeIndex.md#rangeindex-to-numpy)

- [ ] <a id="rangeindex-to-numpy-copy-false"></a>`pandas.RangeIndex.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="rangeindex-to-numpy-copy-true"></a>`pandas.RangeIndex.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-rangeindex-union"></a>

## [`pandas.RangeIndex.union`](../../objects/pandas/RangeIndex.md#rangeindex-union)

- [ ] <a id="rangeindex-union-sort-false"></a>`pandas.RangeIndex.union(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="rangeindex-union-sort-none"></a>`pandas.RangeIndex.union(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="rangeindex-union-sort-true"></a>`pandas.RangeIndex.union(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-rangeindex-value-counts"></a>

## [`pandas.RangeIndex.value_counts`](../../objects/pandas/RangeIndex.md#rangeindex-value-counts)

- [ ] <a id="rangeindex-value-counts-ascending-false"></a>`pandas.RangeIndex.value_counts(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="rangeindex-value-counts-ascending-true"></a>`pandas.RangeIndex.value_counts(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="rangeindex-value-counts-dropna-false"></a>`pandas.RangeIndex.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="rangeindex-value-counts-dropna-true"></a>`pandas.RangeIndex.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="rangeindex-value-counts-normalize-false"></a>`pandas.RangeIndex.value_counts(normalize=False)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default
- [ ] <a id="rangeindex-value-counts-normalize-true"></a>`pandas.RangeIndex.value_counts(normalize=True)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default
- [ ] <a id="rangeindex-value-counts-sort-false"></a>`pandas.RangeIndex.value_counts(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="rangeindex-value-counts-sort-true"></a>`pandas.RangeIndex.value_counts(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-rangeindex-where"></a>

## [`pandas.RangeIndex.where`](../../objects/pandas/RangeIndex.md#rangeindex-where)

- [ ] <a id="rangeindex-where-cond-false"></a>`pandas.RangeIndex.where(cond=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="rangeindex-where-cond-true"></a>`pandas.RangeIndex.where(cond=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-timedeltaindex-array"></a>

## [`pandas.TimedeltaIndex.__array__`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-array)

- [ ] <a id="timedeltaindex-array-copy-false"></a>`pandas.TimedeltaIndex.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="timedeltaindex-array-copy-none"></a>`pandas.TimedeltaIndex.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="timedeltaindex-array-copy-true"></a>`pandas.TimedeltaIndex.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-timedeltaindex-array-wrap"></a>

## [`pandas.TimedeltaIndex.__array_wrap__`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-array-wrap)

- [ ] <a id="timedeltaindex-array-wrap-return-scalar-false"></a>`pandas.TimedeltaIndex.__array_wrap__(return_scalar=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="timedeltaindex-array-wrap-return-scalar-true"></a>`pandas.TimedeltaIndex.__array_wrap__(return_scalar=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-timedeltaindex-argmax"></a>

## [`pandas.TimedeltaIndex.argmax`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-argmax)

- [ ] <a id="timedeltaindex-argmax-skipna-false"></a>`pandas.TimedeltaIndex.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="timedeltaindex-argmax-skipna-true"></a>`pandas.TimedeltaIndex.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-timedeltaindex-argmin"></a>

## [`pandas.TimedeltaIndex.argmin`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-argmin)

- [ ] <a id="timedeltaindex-argmin-skipna-false"></a>`pandas.TimedeltaIndex.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="timedeltaindex-argmin-skipna-true"></a>`pandas.TimedeltaIndex.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-timedeltaindex-astype"></a>

## [`pandas.TimedeltaIndex.astype`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-astype)

- [ ] <a id="timedeltaindex-astype-copy-false"></a>`pandas.TimedeltaIndex.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="timedeltaindex-astype-copy-true"></a>`pandas.TimedeltaIndex.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-timedeltaindex-copy"></a>

## [`pandas.TimedeltaIndex.copy`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-copy-2)

- [ ] <a id="timedeltaindex-copy-deep-false"></a>`pandas.TimedeltaIndex.copy(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="timedeltaindex-copy-deep-true"></a>`pandas.TimedeltaIndex.copy(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-timedeltaindex-difference"></a>

## [`pandas.TimedeltaIndex.difference`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-difference)

- [ ] <a id="timedeltaindex-difference-sort-false"></a>`pandas.TimedeltaIndex.difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="timedeltaindex-difference-sort-none"></a>`pandas.TimedeltaIndex.difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="timedeltaindex-difference-sort-true"></a>`pandas.TimedeltaIndex.difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-timedeltaindex-drop"></a>

## [`pandas.TimedeltaIndex.drop`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-drop)

- [ ] <a id="timedeltaindex-drop-errors-ignore"></a>`pandas.TimedeltaIndex.drop(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="timedeltaindex-drop-errors-raise"></a>`pandas.TimedeltaIndex.drop(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation

<a id="section-pandas-timedeltaindex-drop-duplicates"></a>

## [`pandas.TimedeltaIndex.drop_duplicates`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-drop-duplicates)

- [ ] <a id="timedeltaindex-drop-duplicates-keep-first"></a>`pandas.TimedeltaIndex.drop_duplicates(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="timedeltaindex-drop-duplicates-keep-last"></a>`pandas.TimedeltaIndex.drop_duplicates(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="timedeltaindex-drop-duplicates-keep-false"></a>`pandas.TimedeltaIndex.drop_duplicates(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-timedeltaindex-dropna"></a>

## [`pandas.TimedeltaIndex.dropna`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-dropna)

- [ ] <a id="timedeltaindex-dropna-how-all"></a>`pandas.TimedeltaIndex.dropna(how='all')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="timedeltaindex-dropna-how-any"></a>`pandas.TimedeltaIndex.dropna(how='any')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation

<a id="section-pandas-timedeltaindex-duplicated"></a>

## [`pandas.TimedeltaIndex.duplicated`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-duplicated)

- [ ] <a id="timedeltaindex-duplicated-keep-first"></a>`pandas.TimedeltaIndex.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="timedeltaindex-duplicated-keep-last"></a>`pandas.TimedeltaIndex.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation
- [ ] <a id="timedeltaindex-duplicated-keep-false"></a>`pandas.TimedeltaIndex.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation

<a id="section-pandas-timedeltaindex-factorize"></a>

## [`pandas.TimedeltaIndex.factorize`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-factorize)

- [ ] <a id="timedeltaindex-factorize-sort-false"></a>`pandas.TimedeltaIndex.factorize(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="timedeltaindex-factorize-sort-true"></a>`pandas.TimedeltaIndex.factorize(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="timedeltaindex-factorize-use-na-sentinel-false"></a>`pandas.TimedeltaIndex.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default
- [ ] <a id="timedeltaindex-factorize-use-na-sentinel-true"></a>`pandas.TimedeltaIndex.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default

<a id="section-pandas-timedeltaindex-get-indexer"></a>

## [`pandas.TimedeltaIndex.get_indexer`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-get-indexer)

- [ ] <a id="timedeltaindex-get-indexer-method-backfill"></a>`pandas.TimedeltaIndex.get_indexer(method='backfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="timedeltaindex-get-indexer-method-bfill"></a>`pandas.TimedeltaIndex.get_indexer(method='bfill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="timedeltaindex-get-indexer-method-ffill"></a>`pandas.TimedeltaIndex.get_indexer(method='ffill')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="timedeltaindex-get-indexer-method-nearest"></a>`pandas.TimedeltaIndex.get_indexer(method='nearest')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="timedeltaindex-get-indexer-method-pad"></a>`pandas.TimedeltaIndex.get_indexer(method='pad')` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation
- [ ] <a id="timedeltaindex-get-indexer-method-none"></a>`pandas.TimedeltaIndex.get_indexer(method=None)` Enumerate matching positions for every target, including duplicates, missing labels and mixed numeric dtypes. Check the missing sentinel separately. annotation

<a id="section-pandas-timedeltaindex-get-slice-bound"></a>

## [`pandas.TimedeltaIndex.get_slice_bound`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-get-slice-bound)

- [ ] <a id="timedeltaindex-get-slice-bound-side-left"></a>`pandas.TimedeltaIndex.get_slice_bound(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="timedeltaindex-get-slice-bound-side-right"></a>`pandas.TimedeltaIndex.get_slice_bound(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-timedeltaindex-infer-objects"></a>

## [`pandas.TimedeltaIndex.infer_objects`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-infer-objects)

- [ ] <a id="timedeltaindex-infer-objects-copy-false"></a>`pandas.TimedeltaIndex.infer_objects(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="timedeltaindex-infer-objects-copy-true"></a>`pandas.TimedeltaIndex.infer_objects(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-timedeltaindex-intersection"></a>

## [`pandas.TimedeltaIndex.intersection`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-intersection)

- [ ] <a id="timedeltaindex-intersection-sort-false"></a>`pandas.TimedeltaIndex.intersection(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="timedeltaindex-intersection-sort-true"></a>`pandas.TimedeltaIndex.intersection(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-timedeltaindex-join"></a>

## [`pandas.TimedeltaIndex.join`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-join)

- [ ] <a id="timedeltaindex-join-how-inner"></a>`pandas.TimedeltaIndex.join(how='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="timedeltaindex-join-how-left"></a>`pandas.TimedeltaIndex.join(how='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="timedeltaindex-join-how-outer"></a>`pandas.TimedeltaIndex.join(how='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="timedeltaindex-join-how-right"></a>`pandas.TimedeltaIndex.join(how='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="timedeltaindex-join-return-indexers-false"></a>`pandas.TimedeltaIndex.join(return_indexers=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="timedeltaindex-join-return-indexers-true"></a>`pandas.TimedeltaIndex.join(return_indexers=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="timedeltaindex-join-sort-false"></a>`pandas.TimedeltaIndex.join(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="timedeltaindex-join-sort-true"></a>`pandas.TimedeltaIndex.join(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration

<a id="section-pandas-timedeltaindex-map"></a>

## [`pandas.TimedeltaIndex.map`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-map)

- [ ] <a id="timedeltaindex-map-na-action-ignore"></a>`pandas.TimedeltaIndex.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation
- [ ] <a id="timedeltaindex-map-na-action-none"></a>`pandas.TimedeltaIndex.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation

<a id="section-pandas-timedeltaindex-max"></a>

## [`pandas.TimedeltaIndex.max`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-max)

- [ ] <a id="timedeltaindex-max-skipna-false"></a>`pandas.TimedeltaIndex.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="timedeltaindex-max-skipna-true"></a>`pandas.TimedeltaIndex.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-timedeltaindex-median"></a>

## [`pandas.TimedeltaIndex.median`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-median)

- [ ] <a id="timedeltaindex-median-skipna-false"></a>`pandas.TimedeltaIndex.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="timedeltaindex-median-skipna-true"></a>`pandas.TimedeltaIndex.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-timedeltaindex-memory-usage"></a>

## [`pandas.TimedeltaIndex.memory_usage`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-memory-usage)

- [ ] <a id="timedeltaindex-memory-usage-deep-false"></a>`pandas.TimedeltaIndex.memory_usage(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="timedeltaindex-memory-usage-deep-true"></a>`pandas.TimedeltaIndex.memory_usage(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-timedeltaindex-min"></a>

## [`pandas.TimedeltaIndex.min`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-min)

- [ ] <a id="timedeltaindex-min-skipna-false"></a>`pandas.TimedeltaIndex.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="timedeltaindex-min-skipna-true"></a>`pandas.TimedeltaIndex.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-timedeltaindex-nunique"></a>

## [`pandas.TimedeltaIndex.nunique`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-nunique)

- [ ] <a id="timedeltaindex-nunique-dropna-false"></a>`pandas.TimedeltaIndex.nunique(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="timedeltaindex-nunique-dropna-true"></a>`pandas.TimedeltaIndex.nunique(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default

<a id="section-pandas-timedeltaindex-ravel"></a>

## [`pandas.TimedeltaIndex.ravel`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-ravel)

- [ ] <a id="timedeltaindex-ravel-order-a"></a>`pandas.TimedeltaIndex.ravel(order='A')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="timedeltaindex-ravel-order-c"></a>`pandas.TimedeltaIndex.ravel(order='C')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="timedeltaindex-ravel-order-f"></a>`pandas.TimedeltaIndex.ravel(order='F')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring
- [ ] <a id="timedeltaindex-ravel-order-k"></a>`pandas.TimedeltaIndex.ravel(order='K')` Compare positions, strides and memory sharing with a nonsquare noncontiguous input. docstring

<a id="section-pandas-timedeltaindex-reindex"></a>

## [`pandas.TimedeltaIndex.reindex`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-reindex)

- [ ] <a id="timedeltaindex-reindex-method-backfill"></a>`pandas.TimedeltaIndex.reindex(method='backfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="timedeltaindex-reindex-method-bfill"></a>`pandas.TimedeltaIndex.reindex(method='bfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="timedeltaindex-reindex-method-ffill"></a>`pandas.TimedeltaIndex.reindex(method='ffill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="timedeltaindex-reindex-method-nearest"></a>`pandas.TimedeltaIndex.reindex(method='nearest')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="timedeltaindex-reindex-method-pad"></a>`pandas.TimedeltaIndex.reindex(method='pad')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation
- [ ] <a id="timedeltaindex-reindex-method-none"></a>`pandas.TimedeltaIndex.reindex(method=None)` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation

<a id="section-pandas-timedeltaindex-rename"></a>

## [`pandas.TimedeltaIndex.rename`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-rename)

- [ ] <a id="timedeltaindex-rename-inplace-false"></a>`pandas.TimedeltaIndex.rename(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="timedeltaindex-rename-inplace-true"></a>`pandas.TimedeltaIndex.rename(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration

<a id="section-pandas-timedeltaindex-replace"></a>

## [`pandas.TimedeltaIndex.replace`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-replace)

- [ ] <a id="timedeltaindex-replace-regex-false"></a>`pandas.TimedeltaIndex.replace(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default
- [ ] <a id="timedeltaindex-replace-regex-true"></a>`pandas.TimedeltaIndex.replace(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. boolean default

<a id="section-pandas-timedeltaindex-searchsorted"></a>

## [`pandas.TimedeltaIndex.searchsorted`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-searchsorted)

- [ ] <a id="timedeltaindex-searchsorted-side-left"></a>`pandas.TimedeltaIndex.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration
- [ ] <a id="timedeltaindex-searchsorted-side-right"></a>`pandas.TimedeltaIndex.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, declaration

<a id="section-pandas-timedeltaindex-set-names"></a>

## [`pandas.TimedeltaIndex.set_names`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-set-names)

- [ ] <a id="timedeltaindex-set-names-inplace-false"></a>`pandas.TimedeltaIndex.set_names(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration
- [ ] <a id="timedeltaindex-set-names-inplace-true"></a>`pandas.TimedeltaIndex.set_names(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, declaration

<a id="section-pandas-timedeltaindex-sort-values"></a>

## [`pandas.TimedeltaIndex.sort_values`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-sort-values)

- [ ] <a id="timedeltaindex-sort-values-ascending-false"></a>`pandas.TimedeltaIndex.sort_values(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="timedeltaindex-sort-values-ascending-true"></a>`pandas.TimedeltaIndex.sort_values(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration
- [ ] <a id="timedeltaindex-sort-values-na-position-first"></a>`pandas.TimedeltaIndex.sort_values(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration
- [ ] <a id="timedeltaindex-sort-values-na-position-last"></a>`pandas.TimedeltaIndex.sort_values(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration
- [ ] <a id="timedeltaindex-sort-values-return-indexer-false"></a>`pandas.TimedeltaIndex.sort_values(return_indexer=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration
- [ ] <a id="timedeltaindex-sort-values-return-indexer-true"></a>`pandas.TimedeltaIndex.sort_values(return_indexer=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration

<a id="section-pandas-timedeltaindex-sortlevel"></a>

## [`pandas.TimedeltaIndex.sortlevel`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-sortlevel)

- [ ] <a id="timedeltaindex-sortlevel-ascending-false"></a>`pandas.TimedeltaIndex.sortlevel(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="timedeltaindex-sortlevel-ascending-true"></a>`pandas.TimedeltaIndex.sortlevel(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="timedeltaindex-sortlevel-na-position-first"></a>`pandas.TimedeltaIndex.sortlevel(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="timedeltaindex-sortlevel-na-position-last"></a>`pandas.TimedeltaIndex.sortlevel(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation
- [ ] <a id="timedeltaindex-sortlevel-sort-remaining-false"></a>`pandas.TimedeltaIndex.sortlevel(sort_remaining=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="timedeltaindex-sortlevel-sort-remaining-none"></a>`pandas.TimedeltaIndex.sortlevel(sort_remaining=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="timedeltaindex-sortlevel-sort-remaining-true"></a>`pandas.TimedeltaIndex.sortlevel(sort_remaining=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-timedeltaindex-std"></a>

## [`pandas.TimedeltaIndex.std`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-std)

- [ ] <a id="timedeltaindex-std-keepdims-false"></a>`pandas.TimedeltaIndex.std(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="timedeltaindex-std-keepdims-true"></a>`pandas.TimedeltaIndex.std(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="timedeltaindex-std-skipna-false"></a>`pandas.TimedeltaIndex.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="timedeltaindex-std-skipna-true"></a>`pandas.TimedeltaIndex.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-timedeltaindex-sum"></a>

## [`pandas.TimedeltaIndex.sum`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-sum)

- [ ] <a id="timedeltaindex-sum-keepdims-false"></a>`pandas.TimedeltaIndex.sum(keepdims=False)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="timedeltaindex-sum-keepdims-true"></a>`pandas.TimedeltaIndex.sum(keepdims=True)` Compare shape, axis order, dtype and singleton behavior before and after reduction. annotation, boolean default
- [ ] <a id="timedeltaindex-sum-skipna-false"></a>`pandas.TimedeltaIndex.sum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="timedeltaindex-sum-skipna-true"></a>`pandas.TimedeltaIndex.sum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-timedeltaindex-symmetric-difference"></a>

## [`pandas.TimedeltaIndex.symmetric_difference`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-symmetric-difference)

- [ ] <a id="timedeltaindex-symmetric-difference-sort-false"></a>`pandas.TimedeltaIndex.symmetric_difference(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="timedeltaindex-symmetric-difference-sort-none"></a>`pandas.TimedeltaIndex.symmetric_difference(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="timedeltaindex-symmetric-difference-sort-true"></a>`pandas.TimedeltaIndex.symmetric_difference(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-timedeltaindex-take"></a>

## [`pandas.TimedeltaIndex.take`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-take)

- [ ] <a id="timedeltaindex-take-allow-fill-false"></a>`pandas.TimedeltaIndex.take(allow_fill=False)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation
- [ ] <a id="timedeltaindex-take-allow-fill-true"></a>`pandas.TimedeltaIndex.take(allow_fill=True)` Compare negative positions with the fill sentinel. Include invalid positions and a dtype-changing fill value. annotation
- [ ] <a id="timedeltaindex-take-axis-columns"></a>`pandas.TimedeltaIndex.take(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="timedeltaindex-take-axis-index"></a>`pandas.TimedeltaIndex.take(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="timedeltaindex-take-axis-rows"></a>`pandas.TimedeltaIndex.take(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="timedeltaindex-take-axis-0"></a>`pandas.TimedeltaIndex.take(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring

<a id="section-pandas-timedeltaindex-to-numpy"></a>

## [`pandas.TimedeltaIndex.to_numpy`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-to-numpy)

- [ ] <a id="timedeltaindex-to-numpy-copy-false"></a>`pandas.TimedeltaIndex.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default
- [ ] <a id="timedeltaindex-to-numpy-copy-true"></a>`pandas.TimedeltaIndex.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default

<a id="section-pandas-timedeltaindex-union"></a>

## [`pandas.TimedeltaIndex.union`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-union)

- [ ] <a id="timedeltaindex-union-sort-false"></a>`pandas.TimedeltaIndex.union(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="timedeltaindex-union-sort-none"></a>`pandas.TimedeltaIndex.union(sort=None)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation
- [ ] <a id="timedeltaindex-union-sort-true"></a>`pandas.TimedeltaIndex.union(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation

<a id="section-pandas-timedeltaindex-value-counts"></a>

## [`pandas.TimedeltaIndex.value_counts`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-value-counts)

- [ ] <a id="timedeltaindex-value-counts-ascending-false"></a>`pandas.TimedeltaIndex.value_counts(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="timedeltaindex-value-counts-ascending-true"></a>`pandas.TimedeltaIndex.value_counts(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="timedeltaindex-value-counts-dropna-false"></a>`pandas.TimedeltaIndex.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="timedeltaindex-value-counts-dropna-true"></a>`pandas.TimedeltaIndex.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default
- [ ] <a id="timedeltaindex-value-counts-normalize-false"></a>`pandas.TimedeltaIndex.value_counts(normalize=False)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default
- [ ] <a id="timedeltaindex-value-counts-normalize-true"></a>`pandas.TimedeltaIndex.value_counts(normalize=True)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default
- [ ] <a id="timedeltaindex-value-counts-sort-false"></a>`pandas.TimedeltaIndex.value_counts(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default
- [ ] <a id="timedeltaindex-value-counts-sort-true"></a>`pandas.TimedeltaIndex.value_counts(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default

<a id="section-pandas-timedeltaindex-where"></a>

## [`pandas.TimedeltaIndex.where`](../../objects/pandas/TimedeltaIndex.md#timedeltaindex-where)

- [ ] <a id="timedeltaindex-where-cond-false"></a>`pandas.TimedeltaIndex.where(cond=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="timedeltaindex-where-cond-true"></a>`pandas.TimedeltaIndex.where(cond=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
