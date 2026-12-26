# Parameter choices for Series

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

<a id="section-pandas-flags"></a>

## [`pandas.Flags`](../../reference/series.md#flags)

- [ ] <a id="flags-allows-duplicate-labels-false"></a>`pandas.Flags(allows_duplicate_labels=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="flags-allows-duplicate-labels-true"></a>`pandas.Flags(allows_duplicate_labels=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual

<a id="section-pandas-series"></a>

## [`pandas.Series`](../../reference/series.md#series)

- [ ] <a id="series-copy-false"></a>`pandas.Series(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-copy-none"></a>`pandas.Series(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="series-copy-true"></a>`pandas.Series(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-series-array"></a>

## [`pandas.Series.__array__`](../../reference/series.md#series-array-2)

- [ ] <a id="series-array-copy-false"></a>`pandas.Series.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-array-copy-none"></a>`pandas.Series.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="series-array-copy-true"></a>`pandas.Series.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-series-add"></a>

## [`pandas.Series.add`](../../reference/series.md#series-add)

- [ ] <a id="series-add-axis-columns"></a>`pandas.Series.add(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-add-axis-index"></a>`pandas.Series.add(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-add-axis-rows"></a>`pandas.Series.add(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-add-axis-0"></a>`pandas.Series.add(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-add-prefix"></a>

## [`pandas.Series.add_prefix`](../../reference/series.md#series-add-prefix)

- [ ] <a id="series-add-prefix-axis-columns"></a>`pandas.Series.add_prefix(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-add-prefix-axis-index"></a>`pandas.Series.add_prefix(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-add-prefix-axis-rows"></a>`pandas.Series.add_prefix(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-add-prefix-axis-0"></a>`pandas.Series.add_prefix(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-add-prefix-axis-1"></a>`pandas.Series.add_prefix(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-add-prefix-axis-none"></a>`pandas.Series.add_prefix(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual

<a id="section-pandas-series-add-suffix"></a>

## [`pandas.Series.add_suffix`](../../reference/series.md#series-add-suffix)

- [ ] <a id="series-add-suffix-axis-columns"></a>`pandas.Series.add_suffix(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-add-suffix-axis-index"></a>`pandas.Series.add_suffix(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-add-suffix-axis-rows"></a>`pandas.Series.add_suffix(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-add-suffix-axis-0"></a>`pandas.Series.add_suffix(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-add-suffix-axis-1"></a>`pandas.Series.add_suffix(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-add-suffix-axis-none"></a>`pandas.Series.add_suffix(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual

<a id="section-pandas-series-agg"></a>

## [`pandas.Series.agg`](../../reference/series.md#series-agg)

- [ ] <a id="series-agg-axis-columns"></a>`pandas.Series.agg(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-agg-axis-index"></a>`pandas.Series.agg(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-agg-axis-rows"></a>`pandas.Series.agg(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-agg-axis-0"></a>`pandas.Series.agg(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-aggregate"></a>

## [`pandas.Series.aggregate`](../../reference/series.md#series-aggregate)

- [ ] <a id="series-aggregate-axis-columns"></a>`pandas.Series.aggregate(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-aggregate-axis-index"></a>`pandas.Series.aggregate(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-aggregate-axis-rows"></a>`pandas.Series.aggregate(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-aggregate-axis-0"></a>`pandas.Series.aggregate(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-align"></a>

## [`pandas.Series.align`](../../reference/series.md#series-align)

- [ ] <a id="series-align-axis-columns"></a>`pandas.Series.align(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-align-axis-index"></a>`pandas.Series.align(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-align-axis-rows"></a>`pandas.Series.align(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-align-axis-none"></a>`pandas.Series.align(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-align-copy-false"></a>`pandas.Series.align(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-align-copy-true"></a>`pandas.Series.align(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-align-join-inner"></a>`pandas.Series.align(join='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="series-align-join-left"></a>`pandas.Series.align(join='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="series-align-join-outer"></a>`pandas.Series.align(join='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="series-align-join-right"></a>`pandas.Series.align(join='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual

<a id="section-pandas-series-all"></a>

## [`pandas.Series.all`](../../reference/series.md#series-all)

- [ ] <a id="series-all-axis-columns"></a>`pandas.Series.all(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-all-axis-index"></a>`pandas.Series.all(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-all-axis-rows"></a>`pandas.Series.all(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-all-axis-0"></a>`pandas.Series.all(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-all-axis-1"></a>`pandas.Series.all(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-all-axis-none"></a>`pandas.Series.all(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-all-bool-only-false"></a>`pandas.Series.all(bool_only=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-all-bool-only-true"></a>`pandas.Series.all(bool_only=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-all-skipna-false"></a>`pandas.Series.all(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-all-skipna-true"></a>`pandas.Series.all(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-any"></a>

## [`pandas.Series.any`](../../reference/series.md#series-any)

- [ ] <a id="series-any-axis-columns"></a>`pandas.Series.any(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-any-axis-index"></a>`pandas.Series.any(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-any-axis-rows"></a>`pandas.Series.any(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-any-axis-0"></a>`pandas.Series.any(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-any-axis-1"></a>`pandas.Series.any(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-any-axis-none"></a>`pandas.Series.any(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-any-bool-only-false"></a>`pandas.Series.any(bool_only=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-any-bool-only-true"></a>`pandas.Series.any(bool_only=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-any-skipna-false"></a>`pandas.Series.any(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-any-skipna-true"></a>`pandas.Series.any(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-apply"></a>

## [`pandas.Series.apply`](../../reference/series.md#series-apply)

- [ ] <a id="series-apply-by-row-compat"></a>`pandas.Series.apply(by_row='compat')` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, manual
- [ ] <a id="series-apply-by-row-false"></a>`pandas.Series.apply(by_row=False)` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation

<a id="section-pandas-series-argmax"></a>

## [`pandas.Series.argmax`](../../reference/series.md#series-argmax)

- [ ] <a id="series-argmax-skipna-false"></a>`pandas.Series.argmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-argmax-skipna-true"></a>`pandas.Series.argmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-argmin"></a>

## [`pandas.Series.argmin`](../../reference/series.md#series-argmin)

- [ ] <a id="series-argmin-skipna-false"></a>`pandas.Series.argmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-argmin-skipna-true"></a>`pandas.Series.argmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-argsort"></a>

## [`pandas.Series.argsort`](../../reference/series.md#series-argsort)

- [ ] <a id="series-argsort-axis-columns"></a>`pandas.Series.argsort(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-argsort-axis-index"></a>`pandas.Series.argsort(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-argsort-axis-rows"></a>`pandas.Series.argsort(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-argsort-axis-0"></a>`pandas.Series.argsort(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-argsort-kind-heapsort"></a>`pandas.Series.argsort(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, manual
- [ ] <a id="series-argsort-kind-mergesort"></a>`pandas.Series.argsort(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, manual
- [ ] <a id="series-argsort-kind-quicksort"></a>`pandas.Series.argsort(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, manual
- [ ] <a id="series-argsort-kind-stable"></a>`pandas.Series.argsort(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, manual

<a id="section-pandas-series-asfreq"></a>

## [`pandas.Series.asfreq`](../../reference/series.md#series-asfreq)

- [ ] <a id="series-asfreq-how-e"></a>`pandas.Series.asfreq(how='e')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="series-asfreq-how-end"></a>`pandas.Series.asfreq(how='end')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="series-asfreq-how-s"></a>`pandas.Series.asfreq(how='s')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="series-asfreq-how-start"></a>`pandas.Series.asfreq(how='start')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="series-asfreq-how-none"></a>`pandas.Series.asfreq(how=None)` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="series-asfreq-method-backfill"></a>`pandas.Series.asfreq(method='backfill')` Trace the selected timestamps and distinguish existing missing values from gaps introduced by alignment. annotation, manual, manual list
- [ ] <a id="series-asfreq-method-bfill"></a>`pandas.Series.asfreq(method='bfill')` Trace the selected timestamps and distinguish existing missing values from gaps introduced by alignment. annotation, manual
- [ ] <a id="series-asfreq-method-ffill"></a>`pandas.Series.asfreq(method='ffill')` Trace the selected timestamps and distinguish existing missing values from gaps introduced by alignment. annotation, manual
- [ ] <a id="series-asfreq-method-pad"></a>`pandas.Series.asfreq(method='pad')` Trace the selected timestamps and distinguish existing missing values from gaps introduced by alignment. annotation, manual, manual list
- [ ] <a id="series-asfreq-method-none"></a>`pandas.Series.asfreq(method=None)` Trace the selected timestamps and distinguish existing missing values from gaps introduced by alignment. annotation
- [ ] <a id="series-asfreq-normalize-false"></a>`pandas.Series.asfreq(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. annotation, boolean default, manual
- [ ] <a id="series-asfreq-normalize-true"></a>`pandas.Series.asfreq(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. annotation, boolean default, manual

<a id="section-pandas-series-astype"></a>

## [`pandas.Series.astype`](../../reference/series.md#series-astype)

- [ ] <a id="series-astype-copy-false"></a>`pandas.Series.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-astype-copy-true"></a>`pandas.Series.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-astype-errors-ignore"></a>`pandas.Series.astype(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, manual
- [ ] <a id="series-astype-errors-raise"></a>`pandas.Series.astype(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, manual

<a id="section-pandas-series-at-time"></a>

## [`pandas.Series.at_time`](../../reference/series.md#series-at-time)

- [ ] <a id="series-at-time-asof-false"></a>`pandas.Series.at_time(asof=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-at-time-asof-true"></a>`pandas.Series.at_time(asof=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-at-time-axis-columns"></a>`pandas.Series.at_time(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-at-time-axis-index"></a>`pandas.Series.at_time(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-at-time-axis-rows"></a>`pandas.Series.at_time(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-at-time-axis-0"></a>`pandas.Series.at_time(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-at-time-axis-1"></a>`pandas.Series.at_time(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-at-time-axis-none"></a>`pandas.Series.at_time(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation

<a id="section-pandas-series-between"></a>

## [`pandas.Series.between`](../../reference/series.md#series-between)

- [ ] <a id="series-between-inclusive-both"></a>`pandas.Series.between(inclusive='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="series-between-inclusive-left"></a>`pandas.Series.between(inclusive='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="series-between-inclusive-neither"></a>`pandas.Series.between(inclusive='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="series-between-inclusive-right"></a>`pandas.Series.between(inclusive='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual

<a id="section-pandas-series-between-time"></a>

## [`pandas.Series.between_time`](../../reference/series.md#series-between-time)

- [ ] <a id="series-between-time-axis-columns"></a>`pandas.Series.between_time(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-between-time-axis-index"></a>`pandas.Series.between_time(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-between-time-axis-rows"></a>`pandas.Series.between_time(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-between-time-axis-0"></a>`pandas.Series.between_time(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-between-time-axis-1"></a>`pandas.Series.between_time(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-between-time-axis-none"></a>`pandas.Series.between_time(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-between-time-inclusive-both"></a>`pandas.Series.between_time(inclusive='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="series-between-time-inclusive-left"></a>`pandas.Series.between_time(inclusive='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="series-between-time-inclusive-neither"></a>`pandas.Series.between_time(inclusive='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="series-between-time-inclusive-right"></a>`pandas.Series.between_time(inclusive='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual

<a id="section-pandas-series-bfill"></a>

## [`pandas.Series.bfill`](../../reference/series.md#series-bfill)

- [ ] <a id="series-bfill-axis-columns"></a>`pandas.Series.bfill(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-bfill-axis-index"></a>`pandas.Series.bfill(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-bfill-axis-rows"></a>`pandas.Series.bfill(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-bfill-axis-0"></a>`pandas.Series.bfill(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-bfill-axis-1"></a>`pandas.Series.bfill(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-bfill-axis-none"></a>`pandas.Series.bfill(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-bfill-inplace-false"></a>`pandas.Series.bfill(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="series-bfill-inplace-true"></a>`pandas.Series.bfill(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="series-bfill-limit-area-inside"></a>`pandas.Series.bfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual, manual list
- [ ] <a id="series-bfill-limit-area-outside"></a>`pandas.Series.bfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual, manual list
- [ ] <a id="series-bfill-limit-area-none"></a>`pandas.Series.bfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual

<a id="section-pandas-series-cat-reorder-categories"></a>

## [`pandas.Series.cat.reorder_categories`](../../reference/series.md#series-cat-reorder-categories)

- [ ] <a id="series-cat-reorder-categories-ordered-false"></a>`pandas.Series.cat.reorder_categories(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-cat-reorder-categories-ordered-true"></a>`pandas.Series.cat.reorder_categories(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual

<a id="section-pandas-series-cat-set-categories"></a>

## [`pandas.Series.cat.set_categories`](../../reference/series.md#series-cat-set-categories)

- [ ] <a id="series-cat-set-categories-ordered-false"></a>`pandas.Series.cat.set_categories(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-cat-set-categories-ordered-true"></a>`pandas.Series.cat.set_categories(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-cat-set-categories-rename-false"></a>`pandas.Series.cat.set_categories(rename=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-cat-set-categories-rename-true"></a>`pandas.Series.cat.set_categories(rename=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-series-clip"></a>

## [`pandas.Series.clip`](../../reference/series.md#series-clip)

- [ ] <a id="series-clip-axis-columns"></a>`pandas.Series.clip(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-clip-axis-index"></a>`pandas.Series.clip(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-clip-axis-rows"></a>`pandas.Series.clip(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-clip-axis-0"></a>`pandas.Series.clip(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-clip-axis-1"></a>`pandas.Series.clip(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-clip-axis-none"></a>`pandas.Series.clip(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-clip-inplace-false"></a>`pandas.Series.clip(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="series-clip-inplace-true"></a>`pandas.Series.clip(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual

<a id="section-pandas-series-compare"></a>

## [`pandas.Series.compare`](../../reference/series.md#series-compare)

- [ ] <a id="series-compare-align-axis-columns"></a>`pandas.Series.compare(align_axis='columns')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-compare-align-axis-index"></a>`pandas.Series.compare(align_axis='index')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-compare-align-axis-rows"></a>`pandas.Series.compare(align_axis='rows')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-compare-align-axis-0"></a>`pandas.Series.compare(align_axis=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-compare-align-axis-1"></a>`pandas.Series.compare(align_axis=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-compare-keep-equal-false"></a>`pandas.Series.compare(keep_equal=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-compare-keep-equal-true"></a>`pandas.Series.compare(keep_equal=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-compare-keep-shape-false"></a>`pandas.Series.compare(keep_shape=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-compare-keep-shape-true"></a>`pandas.Series.compare(keep_shape=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-series-convert-dtypes"></a>

## [`pandas.Series.convert_dtypes`](../../reference/series.md#series-convert-dtypes)

- [ ] <a id="series-convert-dtypes-convert-boolean-false"></a>`pandas.Series.convert_dtypes(convert_boolean=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-convert-dtypes-convert-boolean-true"></a>`pandas.Series.convert_dtypes(convert_boolean=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-convert-dtypes-convert-floating-false"></a>`pandas.Series.convert_dtypes(convert_floating=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-convert-dtypes-convert-floating-true"></a>`pandas.Series.convert_dtypes(convert_floating=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-convert-dtypes-convert-integer-false"></a>`pandas.Series.convert_dtypes(convert_integer=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-convert-dtypes-convert-integer-true"></a>`pandas.Series.convert_dtypes(convert_integer=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-convert-dtypes-convert-string-false"></a>`pandas.Series.convert_dtypes(convert_string=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-convert-dtypes-convert-string-true"></a>`pandas.Series.convert_dtypes(convert_string=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-convert-dtypes-dtype-backend-numpy-nullable"></a>`pandas.Series.convert_dtypes(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="series-convert-dtypes-dtype-backend-pyarrow"></a>`pandas.Series.convert_dtypes(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="series-convert-dtypes-infer-objects-false"></a>`pandas.Series.convert_dtypes(infer_objects=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-convert-dtypes-infer-objects-true"></a>`pandas.Series.convert_dtypes(infer_objects=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual

<a id="section-pandas-series-copy"></a>

## [`pandas.Series.copy`](../../reference/series.md#series-copy)

- [ ] <a id="series-copy-deep-false"></a>`pandas.Series.copy(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="series-copy-deep-true"></a>`pandas.Series.copy(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-series-corr"></a>

## [`pandas.Series.corr`](../../reference/series.md#series-corr)

- [ ] <a id="series-corr-method-kendall"></a>`pandas.Series.corr(method='kendall')` Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual
- [ ] <a id="series-corr-method-pearson"></a>`pandas.Series.corr(method='pearson')` Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual
- [ ] <a id="series-corr-method-spearman"></a>`pandas.Series.corr(method='spearman')` Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual

<a id="section-pandas-series-cummax"></a>

## [`pandas.Series.cummax`](../../reference/series.md#series-cummax)

- [ ] <a id="series-cummax-axis-columns"></a>`pandas.Series.cummax(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-cummax-axis-index"></a>`pandas.Series.cummax(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-cummax-axis-rows"></a>`pandas.Series.cummax(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-cummax-axis-0"></a>`pandas.Series.cummax(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-cummax-skipna-false"></a>`pandas.Series.cummax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-cummax-skipna-true"></a>`pandas.Series.cummax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-cummin"></a>

## [`pandas.Series.cummin`](../../reference/series.md#series-cummin)

- [ ] <a id="series-cummin-axis-columns"></a>`pandas.Series.cummin(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-cummin-axis-index"></a>`pandas.Series.cummin(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-cummin-axis-rows"></a>`pandas.Series.cummin(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-cummin-axis-0"></a>`pandas.Series.cummin(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-cummin-skipna-false"></a>`pandas.Series.cummin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-cummin-skipna-true"></a>`pandas.Series.cummin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-cumprod"></a>

## [`pandas.Series.cumprod`](../../reference/series.md#series-cumprod)

- [ ] <a id="series-cumprod-axis-columns"></a>`pandas.Series.cumprod(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-cumprod-axis-index"></a>`pandas.Series.cumprod(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-cumprod-axis-rows"></a>`pandas.Series.cumprod(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-cumprod-axis-0"></a>`pandas.Series.cumprod(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-cumprod-skipna-false"></a>`pandas.Series.cumprod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-cumprod-skipna-true"></a>`pandas.Series.cumprod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-cumsum"></a>

## [`pandas.Series.cumsum`](../../reference/series.md#series-cumsum)

- [ ] <a id="series-cumsum-axis-columns"></a>`pandas.Series.cumsum(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-cumsum-axis-index"></a>`pandas.Series.cumsum(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-cumsum-axis-rows"></a>`pandas.Series.cumsum(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-cumsum-axis-0"></a>`pandas.Series.cumsum(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-cumsum-skipna-false"></a>`pandas.Series.cumsum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-cumsum-skipna-true"></a>`pandas.Series.cumsum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-div"></a>

## [`pandas.Series.div`](../../reference/series.md#series-div)

- [ ] <a id="series-div-axis-columns"></a>`pandas.Series.div(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-div-axis-index"></a>`pandas.Series.div(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-div-axis-rows"></a>`pandas.Series.div(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-div-axis-0"></a>`pandas.Series.div(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-divmod"></a>

## [`pandas.Series.divmod`](../../reference/series.md#series-divmod)

- [ ] <a id="series-divmod-axis-columns"></a>`pandas.Series.divmod(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-divmod-axis-index"></a>`pandas.Series.divmod(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-divmod-axis-rows"></a>`pandas.Series.divmod(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-divmod-axis-0"></a>`pandas.Series.divmod(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-drop"></a>

## [`pandas.Series.drop`](../../reference/series.md#series-drop)

- [ ] <a id="series-drop-axis-columns"></a>`pandas.Series.drop(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="series-drop-axis-index"></a>`pandas.Series.drop(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="series-drop-axis-rows"></a>`pandas.Series.drop(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="series-drop-axis-0"></a>`pandas.Series.drop(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-drop-errors-ignore"></a>`pandas.Series.drop(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration, manual
- [ ] <a id="series-drop-errors-raise"></a>`pandas.Series.drop(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration, manual
- [ ] <a id="series-drop-inplace-false"></a>`pandas.Series.drop(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="series-drop-inplace-true"></a>`pandas.Series.drop(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual

<a id="section-pandas-series-drop-duplicates"></a>

## [`pandas.Series.drop_duplicates`](../../reference/series.md#series-drop-duplicates)

- [ ] <a id="series-drop-duplicates-ignore-index-false"></a>`pandas.Series.drop_duplicates(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="series-drop-duplicates-ignore-index-true"></a>`pandas.Series.drop_duplicates(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="series-drop-duplicates-inplace-false"></a>`pandas.Series.drop_duplicates(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="series-drop-duplicates-inplace-true"></a>`pandas.Series.drop_duplicates(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="series-drop-duplicates-keep-first"></a>`pandas.Series.drop_duplicates(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, declaration, manual, manual list
- [ ] <a id="series-drop-duplicates-keep-last"></a>`pandas.Series.drop_duplicates(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, declaration, manual, manual list
- [ ] <a id="series-drop-duplicates-keep-false"></a>`pandas.Series.drop_duplicates(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, declaration, manual

<a id="section-pandas-series-droplevel"></a>

## [`pandas.Series.droplevel`](../../reference/series.md#series-droplevel)

- [ ] <a id="series-droplevel-axis-columns"></a>`pandas.Series.droplevel(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-droplevel-axis-index"></a>`pandas.Series.droplevel(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-droplevel-axis-rows"></a>`pandas.Series.droplevel(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-droplevel-axis-0"></a>`pandas.Series.droplevel(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-droplevel-axis-1"></a>`pandas.Series.droplevel(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-dropna"></a>

## [`pandas.Series.dropna`](../../reference/series.md#series-dropna)

- [ ] <a id="series-dropna-axis-columns"></a>`pandas.Series.dropna(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="series-dropna-axis-index"></a>`pandas.Series.dropna(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="series-dropna-axis-rows"></a>`pandas.Series.dropna(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="series-dropna-axis-0"></a>`pandas.Series.dropna(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-dropna-how-all"></a>`pandas.Series.dropna(how='all')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="series-dropna-how-any"></a>`pandas.Series.dropna(how='any')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration
- [ ] <a id="series-dropna-how-none"></a>`pandas.Series.dropna(how=None)` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="series-dropna-ignore-index-false"></a>`pandas.Series.dropna(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="series-dropna-ignore-index-true"></a>`pandas.Series.dropna(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="series-dropna-inplace-false"></a>`pandas.Series.dropna(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="series-dropna-inplace-true"></a>`pandas.Series.dropna(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual

<a id="section-pandas-series-dt-as-unit"></a>

## [`pandas.Series.dt.as_unit`](../../reference/series.md#series-dt-as-unit)

- [ ] <a id="series-dt-as-unit-round-ok-false"></a>`pandas.Series.dt.as_unit(round_ok=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-dt-as-unit-round-ok-true"></a>`pandas.Series.dt.as_unit(round_ok=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-dt-as-unit-unit-ms"></a>`pandas.Series.dt.as_unit(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="series-dt-as-unit-unit-ns"></a>`pandas.Series.dt.as_unit(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="series-dt-as-unit-unit-s"></a>`pandas.Series.dt.as_unit(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="series-dt-as-unit-unit-us"></a>`pandas.Series.dt.as_unit(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual

<a id="section-pandas-series-dt-ceil"></a>

## [`pandas.Series.dt.ceil`](../../reference/series.md#series-dt-ceil)

- [ ] <a id="series-dt-ceil-ambiguous-nat"></a>`pandas.Series.dt.ceil(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-ceil-ambiguous-infer"></a>`pandas.Series.dt.ceil(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-ceil-ambiguous-raise"></a>`pandas.Series.dt.ceil(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="series-dt-ceil-ambiguous-false"></a>`pandas.Series.dt.ceil(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="series-dt-ceil-ambiguous-true"></a>`pandas.Series.dt.ceil(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="series-dt-ceil-nonexistent-nat"></a>`pandas.Series.dt.ceil(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-ceil-nonexistent-raise"></a>`pandas.Series.dt.ceil(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="series-dt-ceil-nonexistent-shift-backward"></a>`pandas.Series.dt.ceil(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-ceil-nonexistent-shift-forward"></a>`pandas.Series.dt.ceil(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list

<a id="section-pandas-series-dt-floor"></a>

## [`pandas.Series.dt.floor`](../../reference/series.md#series-dt-floor)

- [ ] <a id="series-dt-floor-ambiguous-nat"></a>`pandas.Series.dt.floor(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-floor-ambiguous-infer"></a>`pandas.Series.dt.floor(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-floor-ambiguous-raise"></a>`pandas.Series.dt.floor(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="series-dt-floor-ambiguous-false"></a>`pandas.Series.dt.floor(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="series-dt-floor-ambiguous-true"></a>`pandas.Series.dt.floor(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="series-dt-floor-nonexistent-nat"></a>`pandas.Series.dt.floor(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-floor-nonexistent-raise"></a>`pandas.Series.dt.floor(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="series-dt-floor-nonexistent-shift-backward"></a>`pandas.Series.dt.floor(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-floor-nonexistent-shift-forward"></a>`pandas.Series.dt.floor(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list

<a id="section-pandas-series-dt-round"></a>

## [`pandas.Series.dt.round`](../../reference/series.md#series-dt-round)

- [ ] <a id="series-dt-round-ambiguous-nat"></a>`pandas.Series.dt.round(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-round-ambiguous-infer"></a>`pandas.Series.dt.round(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-round-ambiguous-raise"></a>`pandas.Series.dt.round(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="series-dt-round-ambiguous-false"></a>`pandas.Series.dt.round(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="series-dt-round-ambiguous-true"></a>`pandas.Series.dt.round(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="series-dt-round-nonexistent-nat"></a>`pandas.Series.dt.round(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-round-nonexistent-raise"></a>`pandas.Series.dt.round(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="series-dt-round-nonexistent-shift-backward"></a>`pandas.Series.dt.round(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-round-nonexistent-shift-forward"></a>`pandas.Series.dt.round(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list

<a id="section-pandas-series-dt-tz-localize"></a>

## [`pandas.Series.dt.tz_localize`](../../reference/series.md#series-dt-tz-localize)

- [ ] <a id="series-dt-tz-localize-ambiguous-nat"></a>`pandas.Series.dt.tz_localize(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-tz-localize-ambiguous-infer"></a>`pandas.Series.dt.tz_localize(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-tz-localize-ambiguous-raise"></a>`pandas.Series.dt.tz_localize(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="series-dt-tz-localize-ambiguous-false"></a>`pandas.Series.dt.tz_localize(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="series-dt-tz-localize-ambiguous-true"></a>`pandas.Series.dt.tz_localize(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="series-dt-tz-localize-nonexistent-nat"></a>`pandas.Series.dt.tz_localize(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-tz-localize-nonexistent-raise"></a>`pandas.Series.dt.tz_localize(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="series-dt-tz-localize-nonexistent-shift-backward"></a>`pandas.Series.dt.tz_localize(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-dt-tz-localize-nonexistent-shift-forward"></a>`pandas.Series.dt.tz_localize(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list

<a id="section-pandas-series-duplicated"></a>

## [`pandas.Series.duplicated`](../../reference/series.md#series-duplicated)

- [ ] <a id="series-duplicated-keep-first"></a>`pandas.Series.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual, manual list
- [ ] <a id="series-duplicated-keep-last"></a>`pandas.Series.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual, manual list
- [ ] <a id="series-duplicated-keep-false"></a>`pandas.Series.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual

<a id="section-pandas-series-eq"></a>

## [`pandas.Series.eq`](../../reference/series.md#series-eq)

- [ ] <a id="series-eq-axis-columns"></a>`pandas.Series.eq(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-eq-axis-index"></a>`pandas.Series.eq(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-eq-axis-rows"></a>`pandas.Series.eq(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-eq-axis-0"></a>`pandas.Series.eq(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-ewm"></a>

## [`pandas.Series.ewm`](../../reference/series.md#series-ewm)

- [ ] <a id="series-ewm-adjust-false"></a>`pandas.Series.ewm(adjust=False)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="series-ewm-adjust-true"></a>`pandas.Series.ewm(adjust=True)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="series-ewm-ignore-na-false"></a>`pandas.Series.ewm(ignore_na=False)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="series-ewm-ignore-na-true"></a>`pandas.Series.ewm(ignore_na=True)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="series-ewm-method-single"></a>`pandas.Series.ewm(method='single')` Compute the weights explicitly. Compare adjusted and recursive updates across gaps, irregular times and missing observations. annotation, manual
- [ ] <a id="series-ewm-method-table"></a>`pandas.Series.ewm(method='table')` Compute the weights explicitly. Compare adjusted and recursive updates across gaps, irregular times and missing observations. annotation, manual

<a id="section-pandas-series-expanding"></a>

## [`pandas.Series.expanding`](../../reference/series.md#series-expanding)

- [ ] <a id="series-expanding-method-single"></a>`pandas.Series.expanding(method='single')` Compare every prefix with a direct calculation over valid entries. Check the first eligible output. annotation, manual
- [ ] <a id="series-expanding-method-table"></a>`pandas.Series.expanding(method='table')` Compare every prefix with a direct calculation over valid entries. Check the first eligible output. annotation, manual

<a id="section-pandas-series-explode"></a>

## [`pandas.Series.explode`](../../reference/series.md#series-explode)

- [ ] <a id="series-explode-ignore-index-false"></a>`pandas.Series.explode(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, manual
- [ ] <a id="series-explode-ignore-index-true"></a>`pandas.Series.explode(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, manual

<a id="section-pandas-series-factorize"></a>

## [`pandas.Series.factorize`](../../reference/series.md#series-factorize)

- [ ] <a id="series-factorize-sort-false"></a>`pandas.Series.factorize(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="series-factorize-sort-true"></a>`pandas.Series.factorize(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="series-factorize-use-na-sentinel-false"></a>`pandas.Series.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default, manual
- [ ] <a id="series-factorize-use-na-sentinel-true"></a>`pandas.Series.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default, manual

<a id="section-pandas-series-ffill"></a>

## [`pandas.Series.ffill`](../../reference/series.md#series-ffill)

- [ ] <a id="series-ffill-axis-columns"></a>`pandas.Series.ffill(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-ffill-axis-index"></a>`pandas.Series.ffill(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-ffill-axis-rows"></a>`pandas.Series.ffill(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-ffill-axis-0"></a>`pandas.Series.ffill(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-ffill-axis-1"></a>`pandas.Series.ffill(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-ffill-axis-none"></a>`pandas.Series.ffill(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-ffill-inplace-false"></a>`pandas.Series.ffill(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="series-ffill-inplace-true"></a>`pandas.Series.ffill(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="series-ffill-limit-area-inside"></a>`pandas.Series.ffill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual, manual list
- [ ] <a id="series-ffill-limit-area-outside"></a>`pandas.Series.ffill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual, manual list
- [ ] <a id="series-ffill-limit-area-none"></a>`pandas.Series.ffill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual

<a id="section-pandas-series-fillna"></a>

## [`pandas.Series.fillna`](../../reference/series.md#series-fillna)

- [ ] <a id="series-fillna-axis-columns"></a>`pandas.Series.fillna(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-fillna-axis-index"></a>`pandas.Series.fillna(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-fillna-axis-rows"></a>`pandas.Series.fillna(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-fillna-axis-0"></a>`pandas.Series.fillna(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-fillna-axis-1"></a>`pandas.Series.fillna(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-fillna-axis-none"></a>`pandas.Series.fillna(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-fillna-inplace-false"></a>`pandas.Series.fillna(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="series-fillna-inplace-true"></a>`pandas.Series.fillna(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual

<a id="section-pandas-series-filter"></a>

## [`pandas.Series.filter`](../../reference/series.md#series-filter)

- [ ] <a id="series-filter-axis-columns"></a>`pandas.Series.filter(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-filter-axis-index"></a>`pandas.Series.filter(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-filter-axis-rows"></a>`pandas.Series.filter(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-filter-axis-0"></a>`pandas.Series.filter(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-filter-axis-1"></a>`pandas.Series.filter(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-filter-axis-none"></a>`pandas.Series.filter(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-filter-na-raise"></a>`pandas.Series.filter(na='raise')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-filter-na-false"></a>`pandas.Series.filter(na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-filter-na-true"></a>`pandas.Series.filter(na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-series-floordiv"></a>

## [`pandas.Series.floordiv`](../../reference/series.md#series-floordiv)

- [ ] <a id="series-floordiv-axis-columns"></a>`pandas.Series.floordiv(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-floordiv-axis-index"></a>`pandas.Series.floordiv(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-floordiv-axis-rows"></a>`pandas.Series.floordiv(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-floordiv-axis-0"></a>`pandas.Series.floordiv(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-ge"></a>

## [`pandas.Series.ge`](../../reference/series.md#series-ge)

- [ ] <a id="series-ge-axis-columns"></a>`pandas.Series.ge(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-ge-axis-index"></a>`pandas.Series.ge(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-ge-axis-rows"></a>`pandas.Series.ge(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-ge-axis-0"></a>`pandas.Series.ge(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-groupby"></a>

## [`pandas.Series.groupby`](../../reference/series.md#series-groupby)

- [ ] <a id="series-groupby-as-index-false"></a>`pandas.Series.groupby(as_index=False)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="series-groupby-as-index-true"></a>`pandas.Series.groupby(as_index=True)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="series-groupby-dropna-false"></a>`pandas.Series.groupby(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="series-groupby-dropna-true"></a>`pandas.Series.groupby(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="series-groupby-group-keys-false"></a>`pandas.Series.groupby(group_keys=False)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="series-groupby-group-keys-true"></a>`pandas.Series.groupby(group_keys=True)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="series-groupby-observed-false"></a>`pandas.Series.groupby(observed=False)` Include unused categories and missing keys. Check which combinations occur, in what order and with which reduction identity. annotation, boolean default, manual
- [ ] <a id="series-groupby-observed-true"></a>`pandas.Series.groupby(observed=True)` Include unused categories and missing keys. Check which combinations occur, in what order and with which reduction identity. annotation, boolean default, manual
- [ ] <a id="series-groupby-sort-false"></a>`pandas.Series.groupby(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="series-groupby-sort-true"></a>`pandas.Series.groupby(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-series-gt"></a>

## [`pandas.Series.gt`](../../reference/series.md#series-gt)

- [ ] <a id="series-gt-axis-columns"></a>`pandas.Series.gt(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-gt-axis-index"></a>`pandas.Series.gt(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-gt-axis-rows"></a>`pandas.Series.gt(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-gt-axis-0"></a>`pandas.Series.gt(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-hist"></a>

## [`pandas.Series.hist`](../../reference/series.md#series-hist)

- [ ] <a id="series-hist-grid-false"></a>`pandas.Series.hist(grid=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-hist-grid-true"></a>`pandas.Series.hist(grid=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-hist-legend-false"></a>`pandas.Series.hist(legend=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-hist-legend-true"></a>`pandas.Series.hist(legend=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-series-idxmax"></a>

## [`pandas.Series.idxmax`](../../reference/series.md#series-idxmax)

- [ ] <a id="series-idxmax-axis-columns"></a>`pandas.Series.idxmax(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-idxmax-axis-index"></a>`pandas.Series.idxmax(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-idxmax-axis-rows"></a>`pandas.Series.idxmax(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-idxmax-axis-0"></a>`pandas.Series.idxmax(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-idxmax-skipna-false"></a>`pandas.Series.idxmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-idxmax-skipna-true"></a>`pandas.Series.idxmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-idxmin"></a>

## [`pandas.Series.idxmin`](../../reference/series.md#series-idxmin)

- [ ] <a id="series-idxmin-axis-columns"></a>`pandas.Series.idxmin(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-idxmin-axis-index"></a>`pandas.Series.idxmin(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-idxmin-axis-rows"></a>`pandas.Series.idxmin(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-idxmin-axis-0"></a>`pandas.Series.idxmin(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-idxmin-skipna-false"></a>`pandas.Series.idxmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-idxmin-skipna-true"></a>`pandas.Series.idxmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-infer-objects"></a>

## [`pandas.Series.infer_objects`](../../reference/series.md#series-infer-objects)

- [ ] <a id="series-infer-objects-copy-false"></a>`pandas.Series.infer_objects(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-infer-objects-copy-true"></a>`pandas.Series.infer_objects(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-series-info"></a>

## [`pandas.Series.info`](../../reference/series.md#series-info)

- [ ] <a id="series-info-memory-usage-false"></a>`pandas.Series.info(memory_usage=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-info-memory-usage-none"></a>`pandas.Series.info(memory_usage=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-info-memory-usage-true"></a>`pandas.Series.info(memory_usage=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-info-show-counts-false"></a>`pandas.Series.info(show_counts=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-info-show-counts-true"></a>`pandas.Series.info(show_counts=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-info-verbose-false"></a>`pandas.Series.info(verbose=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-info-verbose-none"></a>`pandas.Series.info(verbose=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-info-verbose-true"></a>`pandas.Series.info(verbose=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual

<a id="section-pandas-series-interpolate"></a>

## [`pandas.Series.interpolate`](../../reference/series.md#series-interpolate)

- [ ] <a id="series-interpolate-axis-columns"></a>`pandas.Series.interpolate(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-interpolate-axis-index"></a>`pandas.Series.interpolate(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-interpolate-axis-rows"></a>`pandas.Series.interpolate(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-interpolate-axis-0"></a>`pandas.Series.interpolate(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-interpolate-axis-1"></a>`pandas.Series.interpolate(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-interpolate-axis-none"></a>`pandas.Series.interpolate(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-interpolate-inplace-false"></a>`pandas.Series.interpolate(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="series-interpolate-inplace-true"></a>`pandas.Series.interpolate(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="series-interpolate-limit-area-inside"></a>`pandas.Series.interpolate(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual, manual list
- [ ] <a id="series-interpolate-limit-area-outside"></a>`pandas.Series.interpolate(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual, manual list
- [ ] <a id="series-interpolate-limit-area-none"></a>`pandas.Series.interpolate(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual
- [ ] <a id="series-interpolate-limit-direction-backward"></a>`pandas.Series.interpolate(limit_direction='backward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual
- [ ] <a id="series-interpolate-limit-direction-both"></a>`pandas.Series.interpolate(limit_direction='both')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual
- [ ] <a id="series-interpolate-limit-direction-forward"></a>`pandas.Series.interpolate(limit_direction='forward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual
- [ ] <a id="series-interpolate-limit-direction-none"></a>`pandas.Series.interpolate(limit_direction=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="series-interpolate-method-akima"></a>`pandas.Series.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-barycentric"></a>`pandas.Series.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-cubic"></a>`pandas.Series.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-cubicspline"></a>`pandas.Series.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-from-derivatives"></a>`pandas.Series.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-index"></a>`pandas.Series.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-krogh"></a>`pandas.Series.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-linear"></a>`pandas.Series.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-nearest"></a>`pandas.Series.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-pchip"></a>`pandas.Series.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-piecewise-polynomial"></a>`pandas.Series.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-polynomial"></a>`pandas.Series.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-quadratic"></a>`pandas.Series.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-slinear"></a>`pandas.Series.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-spline"></a>`pandas.Series.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-time"></a>`pandas.Series.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-values"></a>`pandas.Series.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list · [Trials](../trials.csv)
- [ ] <a id="series-interpolate-method-zero"></a>`pandas.Series.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation · [Trials](../trials.csv)

<a id="section-pandas-series-kurt"></a>

## [`pandas.Series.kurt`](../../reference/series.md#series-kurt)

- [ ] <a id="series-kurt-axis-columns"></a>`pandas.Series.kurt(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-kurt-axis-index"></a>`pandas.Series.kurt(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-kurt-axis-rows"></a>`pandas.Series.kurt(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-kurt-axis-0"></a>`pandas.Series.kurt(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-kurt-numeric-only-false"></a>`pandas.Series.kurt(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-kurt-numeric-only-true"></a>`pandas.Series.kurt(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-kurt-skipna-false"></a>`pandas.Series.kurt(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-kurt-skipna-true"></a>`pandas.Series.kurt(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-kurtosis"></a>

## [`pandas.Series.kurtosis`](../../reference/series.md#series-kurtosis)

- [ ] <a id="series-kurtosis-axis-columns"></a>`pandas.Series.kurtosis(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-kurtosis-axis-index"></a>`pandas.Series.kurtosis(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-kurtosis-axis-rows"></a>`pandas.Series.kurtosis(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-kurtosis-axis-0"></a>`pandas.Series.kurtosis(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-kurtosis-numeric-only-false"></a>`pandas.Series.kurtosis(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-kurtosis-numeric-only-true"></a>`pandas.Series.kurtosis(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-kurtosis-skipna-false"></a>`pandas.Series.kurtosis(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-kurtosis-skipna-true"></a>`pandas.Series.kurtosis(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-le"></a>

## [`pandas.Series.le`](../../reference/series.md#series-le)

- [ ] <a id="series-le-axis-columns"></a>`pandas.Series.le(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-le-axis-index"></a>`pandas.Series.le(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-le-axis-rows"></a>`pandas.Series.le(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-le-axis-0"></a>`pandas.Series.le(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-lt"></a>

## [`pandas.Series.lt`](../../reference/series.md#series-lt)

- [ ] <a id="series-lt-axis-columns"></a>`pandas.Series.lt(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-lt-axis-index"></a>`pandas.Series.lt(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-lt-axis-rows"></a>`pandas.Series.lt(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-lt-axis-0"></a>`pandas.Series.lt(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-map"></a>

## [`pandas.Series.map`](../../reference/series.md#series-map)

- [ ] <a id="series-map-na-action-ignore"></a>`pandas.Series.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation, manual
- [ ] <a id="series-map-na-action-none"></a>`pandas.Series.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation, manual

<a id="section-pandas-series-mask"></a>

## [`pandas.Series.mask`](../../reference/series.md#series-mask)

- [ ] <a id="series-mask-axis-columns"></a>`pandas.Series.mask(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-mask-axis-index"></a>`pandas.Series.mask(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-mask-axis-rows"></a>`pandas.Series.mask(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-mask-axis-none"></a>`pandas.Series.mask(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-mask-cond-false"></a>`pandas.Series.mask(cond=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-mask-cond-true"></a>`pandas.Series.mask(cond=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-mask-inplace-false"></a>`pandas.Series.mask(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="series-mask-inplace-true"></a>`pandas.Series.mask(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual

<a id="section-pandas-series-max"></a>

## [`pandas.Series.max`](../../reference/series.md#series-max)

- [ ] <a id="series-max-axis-columns"></a>`pandas.Series.max(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-max-axis-index"></a>`pandas.Series.max(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-max-axis-rows"></a>`pandas.Series.max(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-max-axis-0"></a>`pandas.Series.max(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-max-numeric-only-false"></a>`pandas.Series.max(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-max-numeric-only-true"></a>`pandas.Series.max(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-max-skipna-false"></a>`pandas.Series.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-max-skipna-true"></a>`pandas.Series.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-mean"></a>

## [`pandas.Series.mean`](../../reference/series.md#series-mean)

- [ ] <a id="series-mean-axis-columns"></a>`pandas.Series.mean(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-mean-axis-index"></a>`pandas.Series.mean(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-mean-axis-rows"></a>`pandas.Series.mean(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-mean-axis-0"></a>`pandas.Series.mean(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-mean-numeric-only-false"></a>`pandas.Series.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-mean-numeric-only-true"></a>`pandas.Series.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-mean-skipna-false"></a>`pandas.Series.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-mean-skipna-true"></a>`pandas.Series.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-median"></a>

## [`pandas.Series.median`](../../reference/series.md#series-median)

- [ ] <a id="series-median-axis-columns"></a>`pandas.Series.median(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-median-axis-index"></a>`pandas.Series.median(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-median-axis-rows"></a>`pandas.Series.median(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-median-axis-0"></a>`pandas.Series.median(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-median-numeric-only-false"></a>`pandas.Series.median(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-median-numeric-only-true"></a>`pandas.Series.median(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-median-skipna-false"></a>`pandas.Series.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-median-skipna-true"></a>`pandas.Series.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-memory-usage"></a>

## [`pandas.Series.memory_usage`](../../reference/series.md#series-memory-usage)

- [ ] <a id="series-memory-usage-deep-false"></a>`pandas.Series.memory_usage(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="series-memory-usage-deep-true"></a>`pandas.Series.memory_usage(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="series-memory-usage-index-false"></a>`pandas.Series.memory_usage(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="series-memory-usage-index-true"></a>`pandas.Series.memory_usage(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual

<a id="section-pandas-series-min"></a>

## [`pandas.Series.min`](../../reference/series.md#series-min)

- [ ] <a id="series-min-axis-columns"></a>`pandas.Series.min(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-min-axis-index"></a>`pandas.Series.min(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-min-axis-rows"></a>`pandas.Series.min(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-min-axis-0"></a>`pandas.Series.min(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-min-numeric-only-false"></a>`pandas.Series.min(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-min-numeric-only-true"></a>`pandas.Series.min(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-min-skipna-false"></a>`pandas.Series.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-min-skipna-true"></a>`pandas.Series.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-mod"></a>

## [`pandas.Series.mod`](../../reference/series.md#series-mod)

- [ ] <a id="series-mod-axis-columns"></a>`pandas.Series.mod(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-mod-axis-index"></a>`pandas.Series.mod(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-mod-axis-rows"></a>`pandas.Series.mod(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-mod-axis-0"></a>`pandas.Series.mod(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-mode"></a>

## [`pandas.Series.mode`](../../reference/series.md#series-mode)

- [ ] <a id="series-mode-dropna-false"></a>`pandas.Series.mode(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="series-mode-dropna-true"></a>`pandas.Series.mode(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual

<a id="section-pandas-series-mul"></a>

## [`pandas.Series.mul`](../../reference/series.md#series-mul)

- [ ] <a id="series-mul-axis-columns"></a>`pandas.Series.mul(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-mul-axis-index"></a>`pandas.Series.mul(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-mul-axis-rows"></a>`pandas.Series.mul(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-mul-axis-0"></a>`pandas.Series.mul(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-ne"></a>

## [`pandas.Series.ne`](../../reference/series.md#series-ne)

- [ ] <a id="series-ne-axis-columns"></a>`pandas.Series.ne(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-ne-axis-index"></a>`pandas.Series.ne(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-ne-axis-rows"></a>`pandas.Series.ne(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-ne-axis-0"></a>`pandas.Series.ne(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-nlargest"></a>

## [`pandas.Series.nlargest`](../../reference/series.md#series-nlargest)

- [ ] <a id="series-nlargest-keep-all"></a>`pandas.Series.nlargest(keep='all')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="series-nlargest-keep-first"></a>`pandas.Series.nlargest(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="series-nlargest-keep-last"></a>`pandas.Series.nlargest(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual

<a id="section-pandas-series-nsmallest"></a>

## [`pandas.Series.nsmallest`](../../reference/series.md#series-nsmallest)

- [ ] <a id="series-nsmallest-keep-all"></a>`pandas.Series.nsmallest(keep='all')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="series-nsmallest-keep-first"></a>`pandas.Series.nsmallest(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="series-nsmallest-keep-last"></a>`pandas.Series.nsmallest(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual

<a id="section-pandas-series-nunique"></a>

## [`pandas.Series.nunique`](../../reference/series.md#series-nunique)

- [ ] <a id="series-nunique-dropna-false"></a>`pandas.Series.nunique(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="series-nunique-dropna-true"></a>`pandas.Series.nunique(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual

<a id="section-pandas-series-plot"></a>

## [`pandas.Series.plot`](../../reference/series.md#series-plot)

- [ ] <a id="series-plot-colorbar-false"></a>`pandas.Series.plot(colorbar=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-colorbar-true"></a>`pandas.Series.plot(colorbar=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-grid-false"></a>`pandas.Series.plot(grid=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-grid-true"></a>`pandas.Series.plot(grid=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-include-bool-false"></a>`pandas.Series.plot(include_bool=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-include-bool-true"></a>`pandas.Series.plot(include_bool=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-kind-area"></a>`pandas.Series.plot(kind='area')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.Series.plot.area`](../../reference/series.md#series-plot-area) · plot registry
- [ ] <a id="series-plot-kind-bar"></a>`pandas.Series.plot(kind='bar')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.Series.plot.bar`](../../reference/series.md#series-plot-bar) · plot registry
- [ ] <a id="series-plot-kind-barh"></a>`pandas.Series.plot(kind='barh')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.Series.plot.barh`](../../reference/series.md#series-plot-barh) · plot registry
- [ ] <a id="series-plot-kind-box"></a>`pandas.Series.plot(kind='box')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.Series.plot.box`](../../reference/series.md#series-plot-box) · plot registry
- [ ] <a id="series-plot-kind-density"></a>`pandas.Series.plot(kind='density')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.Series.plot.density`](../../reference/series.md#series-plot-density) · plot registry
- [ ] <a id="series-plot-kind-hexbin"></a>`pandas.Series.plot(kind='hexbin')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.Series.plot.hexbin`](../../objects/pandas/Series.plot.md#series-plot-hexbin) · plot registry
- [ ] <a id="series-plot-kind-hist"></a>`pandas.Series.plot(kind='hist')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.Series.plot.hist`](../../reference/series.md#series-plot-hist) · plot registry
- [ ] <a id="series-plot-kind-kde"></a>`pandas.Series.plot(kind='kde')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.Series.plot.kde`](../../reference/series.md#series-plot-kde) · plot registry
- [ ] <a id="series-plot-kind-line"></a>`pandas.Series.plot(kind='line')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.Series.plot.line`](../../reference/series.md#series-plot-line) · plot registry
- [ ] <a id="series-plot-kind-pie"></a>`pandas.Series.plot(kind='pie')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.Series.plot.pie`](../../reference/series.md#series-plot-pie) · plot registry
- [ ] <a id="series-plot-kind-scatter"></a>`pandas.Series.plot(kind='scatter')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.Series.plot.scatter`](../../objects/pandas/Series.plot.md#series-plot-scatter) · plot registry
- [ ] <a id="series-plot-legend-reverse"></a>`pandas.Series.plot(legend='reverse')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-legend-false"></a>`pandas.Series.plot(legend=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="series-plot-legend-true"></a>`pandas.Series.plot(legend=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="series-plot-loglog-sym"></a>`pandas.Series.plot(loglog='sym')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-loglog-false"></a>`pandas.Series.plot(loglog=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="series-plot-loglog-true"></a>`pandas.Series.plot(loglog=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="series-plot-logx-sym"></a>`pandas.Series.plot(logx='sym')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-logx-false"></a>`pandas.Series.plot(logx=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="series-plot-logx-true"></a>`pandas.Series.plot(logx=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="series-plot-logy-sym"></a>`pandas.Series.plot(logy='sym')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-logy-false"></a>`pandas.Series.plot(logy=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="series-plot-logy-true"></a>`pandas.Series.plot(logy=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="series-plot-mark-right-false"></a>`pandas.Series.plot(mark_right=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-mark-right-true"></a>`pandas.Series.plot(mark_right=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-secondary-y-false"></a>`pandas.Series.plot(secondary_y=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="series-plot-secondary-y-true"></a>`pandas.Series.plot(secondary_y=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="series-plot-sharex-false"></a>`pandas.Series.plot(sharex=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-sharex-true"></a>`pandas.Series.plot(sharex=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-sharey-false"></a>`pandas.Series.plot(sharey=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-sharey-true"></a>`pandas.Series.plot(sharey=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-stacked-false"></a>`pandas.Series.plot(stacked=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-stacked-true"></a>`pandas.Series.plot(stacked=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-subplots-false"></a>`pandas.Series.plot(subplots=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-subplots-true"></a>`pandas.Series.plot(subplots=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-table-false"></a>`pandas.Series.plot(table=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="series-plot-table-true"></a>`pandas.Series.plot(table=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="series-plot-use-index-false"></a>`pandas.Series.plot(use_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="series-plot-use-index-true"></a>`pandas.Series.plot(use_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default

<a id="section-pandas-series-plot-area"></a>

## [`pandas.Series.plot.area`](../../reference/series.md#series-plot-area)

- [ ] <a id="series-plot-area-stacked-false"></a>`pandas.Series.plot.area(stacked=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-plot-area-stacked-true"></a>`pandas.Series.plot.area(stacked=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-series-plot-density"></a>

## [`pandas.Series.plot.density`](../../reference/series.md#series-plot-density)

- [ ] <a id="series-plot-density-bw-method-scott"></a>`pandas.Series.plot.density(bw_method='scott')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-plot-density-bw-method-silverman"></a>`pandas.Series.plot.density(bw_method='silverman')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-plot-density-bw-method-none"></a>`pandas.Series.plot.density(bw_method=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-series-plot-kde"></a>

## [`pandas.Series.plot.kde`](../../reference/series.md#series-plot-kde)

- [ ] <a id="series-plot-kde-bw-method-scott"></a>`pandas.Series.plot.kde(bw_method='scott')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-plot-kde-bw-method-silverman"></a>`pandas.Series.plot.kde(bw_method='silverman')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-plot-kde-bw-method-none"></a>`pandas.Series.plot.kde(bw_method=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-series-pow"></a>

## [`pandas.Series.pow`](../../reference/series.md#series-pow)

- [ ] <a id="series-pow-axis-columns"></a>`pandas.Series.pow(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-pow-axis-index"></a>`pandas.Series.pow(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-pow-axis-rows"></a>`pandas.Series.pow(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-pow-axis-0"></a>`pandas.Series.pow(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-prod"></a>

## [`pandas.Series.prod`](../../reference/series.md#series-prod)

- [ ] <a id="series-prod-axis-columns"></a>`pandas.Series.prod(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-prod-axis-index"></a>`pandas.Series.prod(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-prod-axis-rows"></a>`pandas.Series.prod(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-prod-axis-0"></a>`pandas.Series.prod(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-prod-axis-none"></a>`pandas.Series.prod(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-prod-numeric-only-false"></a>`pandas.Series.prod(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-prod-numeric-only-true"></a>`pandas.Series.prod(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-prod-skipna-false"></a>`pandas.Series.prod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-prod-skipna-true"></a>`pandas.Series.prod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-product"></a>

## [`pandas.Series.product`](../../reference/series.md#series-product)

- [ ] <a id="series-product-axis-columns"></a>`pandas.Series.product(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-product-axis-index"></a>`pandas.Series.product(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-product-axis-rows"></a>`pandas.Series.product(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-product-axis-0"></a>`pandas.Series.product(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-product-axis-none"></a>`pandas.Series.product(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-product-numeric-only-false"></a>`pandas.Series.product(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-product-numeric-only-true"></a>`pandas.Series.product(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-product-skipna-false"></a>`pandas.Series.product(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-product-skipna-true"></a>`pandas.Series.product(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-quantile"></a>

## [`pandas.Series.quantile`](../../reference/series.md#series-quantile)

- [ ] <a id="series-quantile-interpolation-higher"></a>`pandas.Series.quantile(interpolation='higher')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, declaration, manual
- [ ] <a id="series-quantile-interpolation-linear"></a>`pandas.Series.quantile(interpolation='linear')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, declaration, manual
- [ ] <a id="series-quantile-interpolation-lower"></a>`pandas.Series.quantile(interpolation='lower')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, declaration, manual
- [ ] <a id="series-quantile-interpolation-midpoint"></a>`pandas.Series.quantile(interpolation='midpoint')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, declaration, manual
- [ ] <a id="series-quantile-interpolation-nearest"></a>`pandas.Series.quantile(interpolation='nearest')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, declaration, manual

<a id="section-pandas-series-radd"></a>

## [`pandas.Series.radd`](../../reference/series.md#series-radd)

- [ ] <a id="series-radd-axis-columns"></a>`pandas.Series.radd(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-radd-axis-index"></a>`pandas.Series.radd(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-radd-axis-rows"></a>`pandas.Series.radd(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-radd-axis-0"></a>`pandas.Series.radd(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-rank"></a>

## [`pandas.Series.rank`](../../reference/series.md#series-rank)

- [ ] <a id="series-rank-ascending-false"></a>`pandas.Series.rank(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="series-rank-ascending-true"></a>`pandas.Series.rank(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="series-rank-axis-columns"></a>`pandas.Series.rank(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-rank-axis-index"></a>`pandas.Series.rank(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-rank-axis-rows"></a>`pandas.Series.rank(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rank-axis-0"></a>`pandas.Series.rank(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-rank-axis-1"></a>`pandas.Series.rank(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-rank-method-average"></a>`pandas.Series.rank(method='average')` Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="series-rank-method-dense"></a>`pandas.Series.rank(method='dense')` Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="series-rank-method-first"></a>`pandas.Series.rank(method='first')` Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="series-rank-method-max"></a>`pandas.Series.rank(method='max')` Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="series-rank-method-min"></a>`pandas.Series.rank(method='min')` Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="series-rank-na-option-bottom"></a>`pandas.Series.rank(na_option='bottom')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-rank-na-option-keep"></a>`pandas.Series.rank(na_option='keep')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-rank-na-option-top"></a>`pandas.Series.rank(na_option='top')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-rank-numeric-only-false"></a>`pandas.Series.rank(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-rank-numeric-only-true"></a>`pandas.Series.rank(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-rank-pct-false"></a>`pandas.Series.rank(pct=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-rank-pct-true"></a>`pandas.Series.rank(pct=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-series-rdiv"></a>

## [`pandas.Series.rdiv`](../../reference/series.md#series-rdiv)

- [ ] <a id="series-rdiv-axis-columns"></a>`pandas.Series.rdiv(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rdiv-axis-index"></a>`pandas.Series.rdiv(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-rdiv-axis-rows"></a>`pandas.Series.rdiv(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rdiv-axis-0"></a>`pandas.Series.rdiv(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-rdivmod"></a>

## [`pandas.Series.rdivmod`](../../reference/series.md#series-rdivmod)

- [ ] <a id="series-rdivmod-axis-columns"></a>`pandas.Series.rdivmod(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rdivmod-axis-index"></a>`pandas.Series.rdivmod(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-rdivmod-axis-rows"></a>`pandas.Series.rdivmod(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rdivmod-axis-0"></a>`pandas.Series.rdivmod(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-reindex"></a>

## [`pandas.Series.reindex`](../../reference/series.md#series-reindex)

- [ ] <a id="series-reindex-axis-columns"></a>`pandas.Series.reindex(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-reindex-axis-index"></a>`pandas.Series.reindex(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-reindex-axis-rows"></a>`pandas.Series.reindex(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-reindex-axis-0"></a>`pandas.Series.reindex(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-reindex-axis-none"></a>`pandas.Series.reindex(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-reindex-copy-false"></a>`pandas.Series.reindex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-reindex-copy-true"></a>`pandas.Series.reindex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-reindex-fill-value-false"></a>`pandas.Series.reindex(fill_value=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-reindex-fill-value-none"></a>`pandas.Series.reindex(fill_value=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-reindex-fill-value-true"></a>`pandas.Series.reindex(fill_value=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-reindex-method-backfill"></a>`pandas.Series.reindex(method='backfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="series-reindex-method-bfill"></a>`pandas.Series.reindex(method='bfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="series-reindex-method-ffill"></a>`pandas.Series.reindex(method='ffill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="series-reindex-method-nearest"></a>`pandas.Series.reindex(method='nearest')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="series-reindex-method-pad"></a>`pandas.Series.reindex(method='pad')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="series-reindex-method-none"></a>`pandas.Series.reindex(method=None)` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual

<a id="section-pandas-series-reindex-like"></a>

## [`pandas.Series.reindex_like`](../../reference/series.md#series-reindex-like)

- [ ] <a id="series-reindex-like-copy-false"></a>`pandas.Series.reindex_like(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-reindex-like-copy-true"></a>`pandas.Series.reindex_like(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-reindex-like-method-backfill"></a>`pandas.Series.reindex_like(method='backfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="series-reindex-like-method-bfill"></a>`pandas.Series.reindex_like(method='bfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="series-reindex-like-method-ffill"></a>`pandas.Series.reindex_like(method='ffill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="series-reindex-like-method-nearest"></a>`pandas.Series.reindex_like(method='nearest')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="series-reindex-like-method-pad"></a>`pandas.Series.reindex_like(method='pad')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="series-reindex-like-method-none"></a>`pandas.Series.reindex_like(method=None)` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual

<a id="section-pandas-series-rename"></a>

## [`pandas.Series.rename`](../../reference/series.md#series-rename)

- [ ] <a id="series-rename-axis-columns"></a>`pandas.Series.rename(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="series-rename-axis-index"></a>`pandas.Series.rename(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="series-rename-axis-rows"></a>`pandas.Series.rename(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="series-rename-axis-0"></a>`pandas.Series.rename(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-rename-axis-none"></a>`pandas.Series.rename(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rename-copy-false"></a>`pandas.Series.rename(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, declaration, manual
- [ ] <a id="series-rename-copy-true"></a>`pandas.Series.rename(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, declaration, manual
- [ ] <a id="series-rename-errors-ignore"></a>`pandas.Series.rename(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration, manual
- [ ] <a id="series-rename-errors-raise"></a>`pandas.Series.rename(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration, manual
- [ ] <a id="series-rename-inplace-false"></a>`pandas.Series.rename(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="series-rename-inplace-true"></a>`pandas.Series.rename(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual

<a id="section-pandas-series-rename-axis"></a>

## [`pandas.Series.rename_axis`](../../reference/series.md#series-rename-axis)

- [ ] <a id="series-rename-axis-axis-columns"></a>`pandas.Series.rename_axis(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="series-rename-axis-axis-index"></a>`pandas.Series.rename_axis(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="series-rename-axis-axis-rows"></a>`pandas.Series.rename_axis(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="series-rename-axis-axis-0"></a>`pandas.Series.rename_axis(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-rename-axis-copy-false"></a>`pandas.Series.rename_axis(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, declaration, manual
- [ ] <a id="series-rename-axis-copy-true"></a>`pandas.Series.rename_axis(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, declaration, manual
- [ ] <a id="series-rename-axis-inplace-false"></a>`pandas.Series.rename_axis(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="series-rename-axis-inplace-true"></a>`pandas.Series.rename_axis(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual

<a id="section-pandas-series-replace"></a>

## [`pandas.Series.replace`](../../reference/series.md#series-replace)

- [ ] <a id="series-replace-inplace-false"></a>`pandas.Series.replace(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="series-replace-inplace-true"></a>`pandas.Series.replace(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="series-replace-regex-false"></a>`pandas.Series.replace(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default, manual
- [ ] <a id="series-replace-regex-true"></a>`pandas.Series.replace(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default, manual

<a id="section-pandas-series-resample"></a>

## [`pandas.Series.resample`](../../reference/series.md#series-resample)

- [ ] <a id="series-resample-closed-left"></a>`pandas.Series.resample(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="series-resample-closed-right"></a>`pandas.Series.resample(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="series-resample-closed-none"></a>`pandas.Series.resample(closed=None)` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="series-resample-convention-e"></a>`pandas.Series.resample(convention='e')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-resample-convention-end"></a>`pandas.Series.resample(convention='end')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-resample-convention-s"></a>`pandas.Series.resample(convention='s')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-resample-convention-start"></a>`pandas.Series.resample(convention='start')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-resample-group-keys-false"></a>`pandas.Series.resample(group_keys=False)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="series-resample-group-keys-true"></a>`pandas.Series.resample(group_keys=True)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="series-resample-label-left"></a>`pandas.Series.resample(label='left')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-resample-label-right"></a>`pandas.Series.resample(label='right')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-resample-label-none"></a>`pandas.Series.resample(label=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-resample-origin-end"></a>`pandas.Series.resample(origin='end')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="series-resample-origin-end-day"></a>`pandas.Series.resample(origin='end_day')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="series-resample-origin-epoch"></a>`pandas.Series.resample(origin='epoch')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="series-resample-origin-start"></a>`pandas.Series.resample(origin='start')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="series-resample-origin-start-day"></a>`pandas.Series.resample(origin='start_day')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list

<a id="section-pandas-series-reset-index"></a>

## [`pandas.Series.reset_index`](../../reference/series.md#series-reset-index)

- [ ] <a id="series-reset-index-allow-duplicates-false"></a>`pandas.Series.reset_index(allow_duplicates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="series-reset-index-allow-duplicates-true"></a>`pandas.Series.reset_index(allow_duplicates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="series-reset-index-drop-false"></a>`pandas.Series.reset_index(drop=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="series-reset-index-drop-true"></a>`pandas.Series.reset_index(drop=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="series-reset-index-inplace-false"></a>`pandas.Series.reset_index(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="series-reset-index-inplace-true"></a>`pandas.Series.reset_index(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual

<a id="section-pandas-series-rfloordiv"></a>

## [`pandas.Series.rfloordiv`](../../reference/series.md#series-rfloordiv)

- [ ] <a id="series-rfloordiv-axis-columns"></a>`pandas.Series.rfloordiv(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rfloordiv-axis-index"></a>`pandas.Series.rfloordiv(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-rfloordiv-axis-rows"></a>`pandas.Series.rfloordiv(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rfloordiv-axis-0"></a>`pandas.Series.rfloordiv(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-rmod"></a>

## [`pandas.Series.rmod`](../../reference/series.md#series-rmod)

- [ ] <a id="series-rmod-axis-columns"></a>`pandas.Series.rmod(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rmod-axis-index"></a>`pandas.Series.rmod(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-rmod-axis-rows"></a>`pandas.Series.rmod(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rmod-axis-0"></a>`pandas.Series.rmod(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-rmul"></a>

## [`pandas.Series.rmul`](../../reference/series.md#series-rmul)

- [ ] <a id="series-rmul-axis-columns"></a>`pandas.Series.rmul(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rmul-axis-index"></a>`pandas.Series.rmul(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-rmul-axis-rows"></a>`pandas.Series.rmul(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rmul-axis-0"></a>`pandas.Series.rmul(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-rolling"></a>

## [`pandas.Series.rolling`](../../reference/series.md#series-rolling)

- [ ] <a id="series-rolling-center-false"></a>`pandas.Series.rolling(center=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-rolling-center-true"></a>`pandas.Series.rolling(center=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-rolling-closed-both"></a>`pandas.Series.rolling(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation · [Trials](../trials.csv)
- [ ] <a id="series-rolling-closed-left"></a>`pandas.Series.rolling(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation · [Trials](../trials.csv)
- [ ] <a id="series-rolling-closed-neither"></a>`pandas.Series.rolling(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation · [Trials](../trials.csv)
- [ ] <a id="series-rolling-closed-right"></a>`pandas.Series.rolling(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation · [Trials](../trials.csv)
- [ ] <a id="series-rolling-closed-none"></a>`pandas.Series.rolling(closed=None)` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation · [Trials](../trials.csv)
- [ ] <a id="series-rolling-method-single"></a>`pandas.Series.rolling(method='single')` Enumerate each window from its bounds. Check closure, centering, step, minimum observations and irregular timestamps. docstring, manual
- [ ] <a id="series-rolling-method-table"></a>`pandas.Series.rolling(method='table')` Enumerate each window from its bounds. Check closure, centering, step, minimum observations and irregular timestamps. docstring, manual

<a id="section-pandas-series-rpow"></a>

## [`pandas.Series.rpow`](../../reference/series.md#series-rpow)

- [ ] <a id="series-rpow-axis-columns"></a>`pandas.Series.rpow(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rpow-axis-index"></a>`pandas.Series.rpow(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-rpow-axis-rows"></a>`pandas.Series.rpow(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rpow-axis-0"></a>`pandas.Series.rpow(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-rsub"></a>

## [`pandas.Series.rsub`](../../reference/series.md#series-rsub)

- [ ] <a id="series-rsub-axis-columns"></a>`pandas.Series.rsub(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rsub-axis-index"></a>`pandas.Series.rsub(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-rsub-axis-rows"></a>`pandas.Series.rsub(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rsub-axis-0"></a>`pandas.Series.rsub(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-rtruediv"></a>

## [`pandas.Series.rtruediv`](../../reference/series.md#series-rtruediv)

- [ ] <a id="series-rtruediv-axis-columns"></a>`pandas.Series.rtruediv(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rtruediv-axis-index"></a>`pandas.Series.rtruediv(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-rtruediv-axis-rows"></a>`pandas.Series.rtruediv(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-rtruediv-axis-0"></a>`pandas.Series.rtruediv(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-sample"></a>

## [`pandas.Series.sample`](../../reference/series.md#series-sample)

- [ ] <a id="series-sample-axis-columns"></a>`pandas.Series.sample(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-sample-axis-index"></a>`pandas.Series.sample(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-sample-axis-rows"></a>`pandas.Series.sample(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-sample-axis-0"></a>`pandas.Series.sample(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-sample-axis-1"></a>`pandas.Series.sample(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-sample-axis-none"></a>`pandas.Series.sample(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-sample-ignore-index-false"></a>`pandas.Series.sample(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, manual
- [ ] <a id="series-sample-ignore-index-true"></a>`pandas.Series.sample(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, manual
- [ ] <a id="series-sample-replace-false"></a>`pandas.Series.sample(replace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-sample-replace-true"></a>`pandas.Series.sample(replace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-series-searchsorted"></a>

## [`pandas.Series.searchsorted`](../../reference/series.md#series-searchsorted)

- [ ] <a id="series-searchsorted-side-left"></a>`pandas.Series.searchsorted(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, manual
- [ ] <a id="series-searchsorted-side-right"></a>`pandas.Series.searchsorted(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, manual

<a id="section-pandas-series-sem"></a>

## [`pandas.Series.sem`](../../reference/series.md#series-sem)

- [ ] <a id="series-sem-axis-columns"></a>`pandas.Series.sem(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-sem-axis-index"></a>`pandas.Series.sem(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-sem-axis-rows"></a>`pandas.Series.sem(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-sem-axis-0"></a>`pandas.Series.sem(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-sem-axis-none"></a>`pandas.Series.sem(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-sem-numeric-only-false"></a>`pandas.Series.sem(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-sem-numeric-only-true"></a>`pandas.Series.sem(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-sem-skipna-false"></a>`pandas.Series.sem(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-sem-skipna-true"></a>`pandas.Series.sem(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-set-axis"></a>

## [`pandas.Series.set_axis`](../../reference/series.md#series-set-axis)

- [ ] <a id="series-set-axis-axis-columns"></a>`pandas.Series.set_axis(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-set-axis-axis-index"></a>`pandas.Series.set_axis(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-set-axis-axis-rows"></a>`pandas.Series.set_axis(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-set-axis-axis-0"></a>`pandas.Series.set_axis(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-set-axis-copy-false"></a>`pandas.Series.set_axis(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-set-axis-copy-true"></a>`pandas.Series.set_axis(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-series-set-flags"></a>

## [`pandas.Series.set_flags`](../../reference/series.md#series-set-flags)

- [ ] <a id="series-set-flags-allows-duplicate-labels-false"></a>`pandas.Series.set_flags(allows_duplicate_labels=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-set-flags-allows-duplicate-labels-none"></a>`pandas.Series.set_flags(allows_duplicate_labels=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-set-flags-allows-duplicate-labels-true"></a>`pandas.Series.set_flags(allows_duplicate_labels=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-set-flags-copy-false"></a>`pandas.Series.set_flags(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-set-flags-copy-true"></a>`pandas.Series.set_flags(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-series-shift"></a>

## [`pandas.Series.shift`](../../reference/series.md#series-shift)

- [ ] <a id="series-shift-axis-columns"></a>`pandas.Series.shift(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-shift-axis-index"></a>`pandas.Series.shift(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-shift-axis-rows"></a>`pandas.Series.shift(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-shift-axis-0"></a>`pandas.Series.shift(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-shift-axis-1"></a>`pandas.Series.shift(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-shift-axis-none"></a>`pandas.Series.shift(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-skew"></a>

## [`pandas.Series.skew`](../../reference/series.md#series-skew)

- [ ] <a id="series-skew-axis-columns"></a>`pandas.Series.skew(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-skew-axis-index"></a>`pandas.Series.skew(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-skew-axis-rows"></a>`pandas.Series.skew(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-skew-axis-0"></a>`pandas.Series.skew(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-skew-numeric-only-false"></a>`pandas.Series.skew(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-skew-numeric-only-true"></a>`pandas.Series.skew(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-skew-skipna-false"></a>`pandas.Series.skew(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-skew-skipna-true"></a>`pandas.Series.skew(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-sort-index"></a>

## [`pandas.Series.sort_index`](../../reference/series.md#series-sort-index)

- [ ] <a id="series-sort-index-ascending-false"></a>`pandas.Series.sort_index(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration, manual
- [ ] <a id="series-sort-index-ascending-true"></a>`pandas.Series.sort_index(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration, manual
- [ ] <a id="series-sort-index-axis-columns"></a>`pandas.Series.sort_index(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="series-sort-index-axis-index"></a>`pandas.Series.sort_index(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="series-sort-index-axis-rows"></a>`pandas.Series.sort_index(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="series-sort-index-axis-0"></a>`pandas.Series.sort_index(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-sort-index-ignore-index-false"></a>`pandas.Series.sort_index(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="series-sort-index-ignore-index-true"></a>`pandas.Series.sort_index(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="series-sort-index-inplace-false"></a>`pandas.Series.sort_index(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="series-sort-index-inplace-true"></a>`pandas.Series.sort_index(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="series-sort-index-kind-heapsort"></a>`pandas.Series.sort_index(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="series-sort-index-kind-mergesort"></a>`pandas.Series.sort_index(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="series-sort-index-kind-quicksort"></a>`pandas.Series.sort_index(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="series-sort-index-kind-stable"></a>`pandas.Series.sort_index(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="series-sort-index-na-position-first"></a>`pandas.Series.sort_index(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration, manual
- [ ] <a id="series-sort-index-na-position-last"></a>`pandas.Series.sort_index(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration, manual
- [ ] <a id="series-sort-index-sort-remaining-false"></a>`pandas.Series.sort_index(sort_remaining=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration, manual
- [ ] <a id="series-sort-index-sort-remaining-true"></a>`pandas.Series.sort_index(sort_remaining=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration, manual

<a id="section-pandas-series-sort-values"></a>

## [`pandas.Series.sort_values`](../../reference/series.md#series-sort-values)

- [ ] <a id="series-sort-values-ascending-false"></a>`pandas.Series.sort_values(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration, manual
- [ ] <a id="series-sort-values-ascending-true"></a>`pandas.Series.sort_values(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration, manual
- [ ] <a id="series-sort-values-axis-columns"></a>`pandas.Series.sort_values(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="series-sort-values-axis-index"></a>`pandas.Series.sort_values(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="series-sort-values-axis-rows"></a>`pandas.Series.sort_values(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="series-sort-values-axis-0"></a>`pandas.Series.sort_values(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-sort-values-ignore-index-false"></a>`pandas.Series.sort_values(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="series-sort-values-ignore-index-true"></a>`pandas.Series.sort_values(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="series-sort-values-inplace-false"></a>`pandas.Series.sort_values(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="series-sort-values-inplace-true"></a>`pandas.Series.sort_values(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="series-sort-values-kind-heapsort"></a>`pandas.Series.sort_values(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="series-sort-values-kind-mergesort"></a>`pandas.Series.sort_values(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="series-sort-values-kind-quicksort"></a>`pandas.Series.sort_values(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="series-sort-values-kind-stable"></a>`pandas.Series.sort_values(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="series-sort-values-na-position-first"></a>`pandas.Series.sort_values(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration, manual
- [ ] <a id="series-sort-values-na-position-last"></a>`pandas.Series.sort_values(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration, manual

<a id="section-pandas-series-sparse-from-coo"></a>

## [`pandas.Series.sparse.from_coo`](../../reference/series.md#series-sparse-from-coo)

- [ ] <a id="series-sparse-from-coo-dense-index-false"></a>`pandas.Series.sparse.from_coo(dense_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-sparse-from-coo-dense-index-true"></a>`pandas.Series.sparse.from_coo(dense_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-series-sparse-to-coo"></a>

## [`pandas.Series.sparse.to_coo`](../../reference/series.md#series-sparse-to-coo)

- [ ] <a id="series-sparse-to-coo-sort-labels-false"></a>`pandas.Series.sparse.to_coo(sort_labels=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-sparse-to-coo-sort-labels-true"></a>`pandas.Series.sparse.to_coo(sort_labels=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-series-squeeze"></a>

## [`pandas.Series.squeeze`](../../reference/series.md#series-squeeze)

- [ ] <a id="series-squeeze-axis-columns"></a>`pandas.Series.squeeze(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-squeeze-axis-index"></a>`pandas.Series.squeeze(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-squeeze-axis-rows"></a>`pandas.Series.squeeze(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-squeeze-axis-0"></a>`pandas.Series.squeeze(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-squeeze-axis-1"></a>`pandas.Series.squeeze(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-squeeze-axis-none"></a>`pandas.Series.squeeze(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual

<a id="section-pandas-series-std"></a>

## [`pandas.Series.std`](../../reference/series.md#series-std)

- [ ] <a id="series-std-axis-columns"></a>`pandas.Series.std(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-std-axis-index"></a>`pandas.Series.std(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-std-axis-rows"></a>`pandas.Series.std(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-std-axis-0"></a>`pandas.Series.std(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-std-axis-none"></a>`pandas.Series.std(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-std-numeric-only-false"></a>`pandas.Series.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-std-numeric-only-true"></a>`pandas.Series.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-std-skipna-false"></a>`pandas.Series.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-std-skipna-true"></a>`pandas.Series.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-str-cat"></a>

## [`pandas.Series.str.cat`](../../reference/series.md#series-str-cat)

- [ ] <a id="series-str-cat-join-inner"></a>`pandas.Series.str.cat(join='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="series-str-cat-join-left"></a>`pandas.Series.str.cat(join='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="series-str-cat-join-outer"></a>`pandas.Series.str.cat(join='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="series-str-cat-join-right"></a>`pandas.Series.str.cat(join='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual

<a id="section-pandas-series-str-contains"></a>

## [`pandas.Series.str.contains`](../../reference/series.md#series-str-contains)

- [ ] <a id="series-str-contains-case-false"></a>`pandas.Series.str.contains(case=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default, manual
- [ ] <a id="series-str-contains-case-true"></a>`pandas.Series.str.contains(case=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default, manual
- [ ] <a id="series-str-contains-regex-false"></a>`pandas.Series.str.contains(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default, manual
- [ ] <a id="series-str-contains-regex-true"></a>`pandas.Series.str.contains(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default, manual

<a id="section-pandas-series-str-endswith"></a>

## [`pandas.Series.str.endswith`](../../reference/series.md#series-str-endswith)

- [ ] <a id="series-str-endswith-na-false"></a>`pandas.Series.str.endswith(na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-str-endswith-na-true"></a>`pandas.Series.str.endswith(na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-series-str-extract"></a>

## [`pandas.Series.str.extract`](../../reference/series.md#series-str-extract)

- [ ] <a id="series-str-extract-expand-false"></a>`pandas.Series.str.extract(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default, manual · [Trials](../trials.csv)
- [ ] <a id="series-str-extract-expand-true"></a>`pandas.Series.str.extract(expand=True)` Check the result type and the return on omission. Enumerate matches and captured groups. Check optional groups, nonmatching rows, index repetition and column names. [`pandas.DataFrame`](../../reference/frame.md#dataframe) · annotation, boolean default, manual · [Trials](../trials.csv)

<a id="section-pandas-series-str-fullmatch"></a>

## [`pandas.Series.str.fullmatch`](../../reference/series.md#series-str-fullmatch)

- [ ] <a id="series-str-fullmatch-case-false"></a>`pandas.Series.str.fullmatch(case=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default, manual
- [ ] <a id="series-str-fullmatch-case-true"></a>`pandas.Series.str.fullmatch(case=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default, manual

<a id="section-pandas-series-str-match"></a>

## [`pandas.Series.str.match`](../../reference/series.md#series-str-match)

- [ ] <a id="series-str-match-case-false"></a>`pandas.Series.str.match(case=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, manual
- [ ] <a id="series-str-match-case-true"></a>`pandas.Series.str.match(case=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, manual

<a id="section-pandas-series-str-normalize"></a>

## [`pandas.Series.str.normalize`](../../reference/series.md#series-str-normalize)

- [ ] <a id="series-str-normalize-form-nfc"></a>`pandas.Series.str.normalize(form='NFC')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-str-normalize-form-nfd"></a>`pandas.Series.str.normalize(form='NFD')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-str-normalize-form-nfkc"></a>`pandas.Series.str.normalize(form='NFKC')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-str-normalize-form-nfkd"></a>`pandas.Series.str.normalize(form='NFKD')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual

<a id="section-pandas-series-str-pad"></a>

## [`pandas.Series.str.pad`](../../reference/series.md#series-str-pad)

- [ ] <a id="series-str-pad-side-both"></a>`pandas.Series.str.pad(side='both')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, manual
- [ ] <a id="series-str-pad-side-left"></a>`pandas.Series.str.pad(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, manual
- [ ] <a id="series-str-pad-side-right"></a>`pandas.Series.str.pad(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation, manual

<a id="section-pandas-series-str-partition"></a>

## [`pandas.Series.str.partition`](../../reference/series.md#series-str-partition)

- [ ] <a id="series-str-partition-expand-false"></a>`pandas.Series.str.partition(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default, manual
- [ ] <a id="series-str-partition-expand-true"></a>`pandas.Series.str.partition(expand=True)` Check the result type and the return on omission. Compare field order and width at repeated delimiters and absent separators. Check expansion, limits, regex handling and padding. [`pandas.DataFrame`](../../reference/frame.md#dataframe) · annotation, boolean default, manual

<a id="section-pandas-series-str-replace"></a>

## [`pandas.Series.str.replace`](../../reference/series.md#series-str-replace)

- [ ] <a id="series-str-replace-case-false"></a>`pandas.Series.str.replace(case=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, manual
- [ ] <a id="series-str-replace-case-none"></a>`pandas.Series.str.replace(case=None)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation
- [ ] <a id="series-str-replace-case-true"></a>`pandas.Series.str.replace(case=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, manual
- [ ] <a id="series-str-replace-regex-false"></a>`pandas.Series.str.replace(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default, manual
- [ ] <a id="series-str-replace-regex-true"></a>`pandas.Series.str.replace(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default, manual

<a id="section-pandas-series-str-rpartition"></a>

## [`pandas.Series.str.rpartition`](../../reference/series.md#series-str-rpartition)

- [ ] <a id="series-str-rpartition-expand-false"></a>`pandas.Series.str.rpartition(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default, manual
- [ ] <a id="series-str-rpartition-expand-true"></a>`pandas.Series.str.rpartition(expand=True)` Check the result type and the return on omission. Compare field order and width at repeated delimiters and absent separators. Check expansion, limits, regex handling and padding. [`pandas.DataFrame`](../../reference/frame.md#dataframe) · annotation, boolean default, manual

<a id="section-pandas-series-str-rsplit"></a>

## [`pandas.Series.str.rsplit`](../../reference/series.md#series-str-rsplit)

- [ ] <a id="series-str-rsplit-expand-false"></a>`pandas.Series.str.rsplit(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default, manual
- [ ] <a id="series-str-rsplit-expand-true"></a>`pandas.Series.str.rsplit(expand=True)` Check the result type and the return on omission. Compare field order and width at repeated delimiters and absent separators. Check expansion, limits, regex handling and padding. [`pandas.DataFrame`](../../reference/frame.md#dataframe) · annotation, boolean default, manual

<a id="section-pandas-series-str-split"></a>

## [`pandas.Series.str.split`](../../reference/series.md#series-str-split)

- [ ] <a id="series-str-split-expand-false"></a>`pandas.Series.str.split(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default, manual
- [ ] <a id="series-str-split-expand-true"></a>`pandas.Series.str.split(expand=True)` Check the result type and the return on omission. Compare field order and width at repeated delimiters and absent separators. Check expansion, limits, regex handling and padding. [`pandas.DataFrame`](../../reference/frame.md#dataframe) · annotation, boolean default, manual
- [ ] <a id="series-str-split-regex-false"></a>`pandas.Series.str.split(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, manual
- [ ] <a id="series-str-split-regex-none"></a>`pandas.Series.str.split(regex=None)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation
- [ ] <a id="series-str-split-regex-true"></a>`pandas.Series.str.split(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, manual

<a id="section-pandas-series-str-startswith"></a>

## [`pandas.Series.str.startswith`](../../reference/series.md#series-str-startswith)

- [ ] <a id="series-str-startswith-na-false"></a>`pandas.Series.str.startswith(na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-str-startswith-na-true"></a>`pandas.Series.str.startswith(na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-series-str-wrap"></a>

## [`pandas.Series.str.wrap`](../../reference/series.md#series-str-wrap)

- [ ] <a id="series-str-wrap-break-long-words-false"></a>`pandas.Series.str.wrap(break_long_words=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-str-wrap-break-long-words-true"></a>`pandas.Series.str.wrap(break_long_words=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-str-wrap-break-on-hyphens-false"></a>`pandas.Series.str.wrap(break_on_hyphens=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-str-wrap-break-on-hyphens-true"></a>`pandas.Series.str.wrap(break_on_hyphens=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-str-wrap-drop-whitespace-false"></a>`pandas.Series.str.wrap(drop_whitespace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-str-wrap-drop-whitespace-true"></a>`pandas.Series.str.wrap(drop_whitespace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-str-wrap-expand-tabs-false"></a>`pandas.Series.str.wrap(expand_tabs=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-str-wrap-expand-tabs-true"></a>`pandas.Series.str.wrap(expand_tabs=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-str-wrap-fix-sentence-endings-false"></a>`pandas.Series.str.wrap(fix_sentence_endings=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-str-wrap-fix-sentence-endings-true"></a>`pandas.Series.str.wrap(fix_sentence_endings=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-str-wrap-replace-whitespace-false"></a>`pandas.Series.str.wrap(replace_whitespace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-str-wrap-replace-whitespace-true"></a>`pandas.Series.str.wrap(replace_whitespace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-series-sub"></a>

## [`pandas.Series.sub`](../../reference/series.md#series-sub)

- [ ] <a id="series-sub-axis-columns"></a>`pandas.Series.sub(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-sub-axis-index"></a>`pandas.Series.sub(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-sub-axis-rows"></a>`pandas.Series.sub(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-sub-axis-0"></a>`pandas.Series.sub(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-sum"></a>

## [`pandas.Series.sum`](../../reference/series.md#series-sum)

- [ ] <a id="series-sum-axis-columns"></a>`pandas.Series.sum(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-sum-axis-index"></a>`pandas.Series.sum(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-sum-axis-rows"></a>`pandas.Series.sum(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-sum-axis-0"></a>`pandas.Series.sum(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-sum-axis-none"></a>`pandas.Series.sum(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-sum-numeric-only-false"></a>`pandas.Series.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-sum-numeric-only-true"></a>`pandas.Series.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-sum-skipna-false"></a>`pandas.Series.sum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-sum-skipna-true"></a>`pandas.Series.sum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-swaplevel"></a>

## [`pandas.Series.swaplevel`](../../reference/series.md#series-swaplevel)

- [ ] <a id="series-swaplevel-copy-false"></a>`pandas.Series.swaplevel(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-swaplevel-copy-true"></a>`pandas.Series.swaplevel(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-series-take"></a>

## [`pandas.Series.take`](../../reference/series.md#series-take)

- [ ] <a id="series-take-axis-columns"></a>`pandas.Series.take(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-take-axis-index"></a>`pandas.Series.take(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-take-axis-rows"></a>`pandas.Series.take(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-take-axis-0"></a>`pandas.Series.take(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-take-axis-1"></a>`pandas.Series.take(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-to-clipboard"></a>

## [`pandas.Series.to_clipboard`](../../reference/series.md#series-to-clipboard)

- [ ] <a id="series-to-clipboard-excel-false"></a>`pandas.Series.to_clipboard(excel=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-to-clipboard-excel-true"></a>`pandas.Series.to_clipboard(excel=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-series-to-csv"></a>

## [`pandas.Series.to_csv`](../../reference/series.md#series-to-csv)

- [ ] <a id="series-to-csv-compression-bz2"></a>`pandas.Series.to_csv(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="series-to-csv-compression-gzip"></a>`pandas.Series.to_csv(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="series-to-csv-compression-infer"></a>`pandas.Series.to_csv(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="series-to-csv-compression-tar"></a>`pandas.Series.to_csv(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="series-to-csv-compression-xz"></a>`pandas.Series.to_csv(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="series-to-csv-compression-zip"></a>`pandas.Series.to_csv(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="series-to-csv-compression-zstd"></a>`pandas.Series.to_csv(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="series-to-csv-doublequote-false"></a>`pandas.Series.to_csv(doublequote=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-csv-doublequote-true"></a>`pandas.Series.to_csv(doublequote=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-csv-errors-backslashreplace"></a>`pandas.Series.to_csv(errors='backslashreplace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="series-to-csv-errors-ignore"></a>`pandas.Series.to_csv(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="series-to-csv-errors-namereplace"></a>`pandas.Series.to_csv(errors='namereplace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="series-to-csv-errors-replace"></a>`pandas.Series.to_csv(errors='replace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="series-to-csv-errors-strict"></a>`pandas.Series.to_csv(errors='strict')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="series-to-csv-errors-surrogateescape"></a>`pandas.Series.to_csv(errors='surrogateescape')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="series-to-csv-errors-xmlcharrefreplace"></a>`pandas.Series.to_csv(errors='xmlcharrefreplace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="series-to-csv-header-false"></a>`pandas.Series.to_csv(header=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-csv-header-true"></a>`pandas.Series.to_csv(header=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-csv-index-false"></a>`pandas.Series.to_csv(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-csv-index-true"></a>`pandas.Series.to_csv(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-csv-mode-a"></a>`pandas.Series.to_csv(mode='a')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list
- [ ] <a id="series-to-csv-mode-w"></a>`pandas.Series.to_csv(mode='w')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list
- [ ] <a id="series-to-csv-mode-x"></a>`pandas.Series.to_csv(mode='x')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list

<a id="section-pandas-series-to-excel"></a>

## [`pandas.Series.to_excel`](../../reference/series.md#series-to-excel)

- [ ] <a id="series-to-excel-autofilter-false"></a>`pandas.Series.to_excel(autofilter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-to-excel-autofilter-true"></a>`pandas.Series.to_excel(autofilter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-to-excel-engine-openpyxl"></a>`pandas.Series.to_excel(engine='openpyxl')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="series-to-excel-engine-xlsxwriter"></a>`pandas.Series.to_excel(engine='xlsxwriter')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="series-to-excel-engine-none"></a>`pandas.Series.to_excel(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="series-to-excel-header-false"></a>`pandas.Series.to_excel(header=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="series-to-excel-header-true"></a>`pandas.Series.to_excel(header=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="series-to-excel-index-false"></a>`pandas.Series.to_excel(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="series-to-excel-index-true"></a>`pandas.Series.to_excel(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="series-to-excel-merge-cells-columns"></a>`pandas.Series.to_excel(merge_cells='columns')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-to-excel-merge-cells-false"></a>`pandas.Series.to_excel(merge_cells=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-to-excel-merge-cells-true"></a>`pandas.Series.to_excel(merge_cells=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-series-to-hdf"></a>

## [`pandas.Series.to_hdf`](../../reference/series.md#series-to-hdf)

- [ ] <a id="series-to-hdf-append-false"></a>`pandas.Series.to_hdf(append=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-to-hdf-append-true"></a>`pandas.Series.to_hdf(append=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-to-hdf-complib-blosc"></a>`pandas.Series.to_hdf(complib='blosc')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-to-hdf-complib-bzip2"></a>`pandas.Series.to_hdf(complib='bzip2')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-to-hdf-complib-lzo"></a>`pandas.Series.to_hdf(complib='lzo')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-to-hdf-complib-zlib"></a>`pandas.Series.to_hdf(complib='zlib')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-to-hdf-complib-none"></a>`pandas.Series.to_hdf(complib=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-to-hdf-data-columns-none"></a>`pandas.Series.to_hdf(data_columns=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-to-hdf-data-columns-true"></a>`pandas.Series.to_hdf(data_columns=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-to-hdf-dropna-false"></a>`pandas.Series.to_hdf(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, manual
- [ ] <a id="series-to-hdf-dropna-true"></a>`pandas.Series.to_hdf(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, manual
- [ ] <a id="series-to-hdf-errors-backslashreplace"></a>`pandas.Series.to_hdf(errors='backslashreplace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="series-to-hdf-errors-ignore"></a>`pandas.Series.to_hdf(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="series-to-hdf-errors-namereplace"></a>`pandas.Series.to_hdf(errors='namereplace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="series-to-hdf-errors-replace"></a>`pandas.Series.to_hdf(errors='replace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="series-to-hdf-errors-strict"></a>`pandas.Series.to_hdf(errors='strict')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="series-to-hdf-errors-surrogateescape"></a>`pandas.Series.to_hdf(errors='surrogateescape')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="series-to-hdf-errors-xmlcharrefreplace"></a>`pandas.Series.to_hdf(errors='xmlcharrefreplace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="series-to-hdf-format-fixed"></a>`pandas.Series.to_hdf(format='fixed')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual, manual list
- [ ] <a id="series-to-hdf-format-table"></a>`pandas.Series.to_hdf(format='table')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual, manual list
- [ ] <a id="series-to-hdf-format-none"></a>`pandas.Series.to_hdf(format=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-to-hdf-index-false"></a>`pandas.Series.to_hdf(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="series-to-hdf-index-true"></a>`pandas.Series.to_hdf(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="series-to-hdf-mode-a"></a>`pandas.Series.to_hdf(mode='a')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual, manual list
- [ ] <a id="series-to-hdf-mode-r"></a>`pandas.Series.to_hdf(mode='r+')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual, manual list
- [ ] <a id="series-to-hdf-mode-w"></a>`pandas.Series.to_hdf(mode='w')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual, manual list

<a id="section-pandas-series-to-json"></a>

## [`pandas.Series.to_json`](../../reference/series.md#series-to-json)

- [ ] <a id="series-to-json-compression-bz2"></a>`pandas.Series.to_json(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="series-to-json-compression-gzip"></a>`pandas.Series.to_json(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="series-to-json-compression-infer"></a>`pandas.Series.to_json(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="series-to-json-compression-tar"></a>`pandas.Series.to_json(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="series-to-json-compression-xz"></a>`pandas.Series.to_json(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="series-to-json-compression-zip"></a>`pandas.Series.to_json(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="series-to-json-compression-zstd"></a>`pandas.Series.to_json(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="series-to-json-date-format-epoch"></a>`pandas.Series.to_json(date_format='epoch')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-to-json-date-format-iso"></a>`pandas.Series.to_json(date_format='iso')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-to-json-date-format-none"></a>`pandas.Series.to_json(date_format=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-to-json-date-unit-ms"></a>`pandas.Series.to_json(date_unit='ms')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-to-json-date-unit-ns"></a>`pandas.Series.to_json(date_unit='ns')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-to-json-date-unit-s"></a>`pandas.Series.to_json(date_unit='s')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-to-json-date-unit-us"></a>`pandas.Series.to_json(date_unit='us')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-to-json-force-ascii-false"></a>`pandas.Series.to_json(force_ascii=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-to-json-force-ascii-true"></a>`pandas.Series.to_json(force_ascii=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-to-json-index-false"></a>`pandas.Series.to_json(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, manual
- [ ] <a id="series-to-json-index-none"></a>`pandas.Series.to_json(index=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="series-to-json-index-true"></a>`pandas.Series.to_json(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, manual
- [ ] <a id="series-to-json-lines-false"></a>`pandas.Series.to_json(lines=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-to-json-lines-true"></a>`pandas.Series.to_json(lines=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-to-json-mode-a"></a>`pandas.Series.to_json(mode='a')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-to-json-mode-w"></a>`pandas.Series.to_json(mode='w')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-to-json-orient-columns"></a>`pandas.Series.to_json(orient='columns')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation
- [ ] <a id="series-to-json-orient-index"></a>`pandas.Series.to_json(orient='index')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation
- [ ] <a id="series-to-json-orient-records"></a>`pandas.Series.to_json(orient='records')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation
- [ ] <a id="series-to-json-orient-split"></a>`pandas.Series.to_json(orient='split')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation
- [ ] <a id="series-to-json-orient-table"></a>`pandas.Series.to_json(orient='table')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation
- [ ] <a id="series-to-json-orient-values"></a>`pandas.Series.to_json(orient='values')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation
- [ ] <a id="series-to-json-orient-none"></a>`pandas.Series.to_json(orient=None)` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation

<a id="section-pandas-series-to-latex"></a>

## [`pandas.Series.to_latex`](../../reference/series.md#series-to-latex)

- [ ] <a id="series-to-latex-bold-rows-false"></a>`pandas.Series.to_latex(bold_rows=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-latex-bold-rows-true"></a>`pandas.Series.to_latex(bold_rows=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-latex-escape-false"></a>`pandas.Series.to_latex(escape=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="series-to-latex-escape-none"></a>`pandas.Series.to_latex(escape=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-to-latex-escape-true"></a>`pandas.Series.to_latex(escape=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="series-to-latex-header-false"></a>`pandas.Series.to_latex(header=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-latex-header-true"></a>`pandas.Series.to_latex(header=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-latex-index-false"></a>`pandas.Series.to_latex(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-latex-index-true"></a>`pandas.Series.to_latex(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-latex-index-names-false"></a>`pandas.Series.to_latex(index_names=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-latex-index-names-true"></a>`pandas.Series.to_latex(index_names=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-latex-longtable-false"></a>`pandas.Series.to_latex(longtable=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="series-to-latex-longtable-none"></a>`pandas.Series.to_latex(longtable=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-to-latex-longtable-true"></a>`pandas.Series.to_latex(longtable=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="series-to-latex-multicolumn-false"></a>`pandas.Series.to_latex(multicolumn=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="series-to-latex-multicolumn-none"></a>`pandas.Series.to_latex(multicolumn=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-to-latex-multicolumn-true"></a>`pandas.Series.to_latex(multicolumn=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="series-to-latex-multirow-false"></a>`pandas.Series.to_latex(multirow=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="series-to-latex-multirow-none"></a>`pandas.Series.to_latex(multirow=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-to-latex-multirow-true"></a>`pandas.Series.to_latex(multirow=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="series-to-latex-sparsify-false"></a>`pandas.Series.to_latex(sparsify=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="series-to-latex-sparsify-none"></a>`pandas.Series.to_latex(sparsify=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="series-to-latex-sparsify-true"></a>`pandas.Series.to_latex(sparsify=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual

<a id="section-pandas-series-to-markdown"></a>

## [`pandas.Series.to_markdown`](../../reference/series.md#series-to-markdown)

- [ ] <a id="series-to-markdown-index-false"></a>`pandas.Series.to_markdown(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-markdown-index-true"></a>`pandas.Series.to_markdown(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual

<a id="section-pandas-series-to-numpy"></a>

## [`pandas.Series.to_numpy`](../../reference/series.md#series-to-numpy)

- [ ] <a id="series-to-numpy-copy-false"></a>`pandas.Series.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="series-to-numpy-copy-true"></a>`pandas.Series.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-series-to-period"></a>

## [`pandas.Series.to_period`](../../reference/series.md#series-to-period)

- [ ] <a id="series-to-period-copy-false"></a>`pandas.Series.to_period(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-to-period-copy-true"></a>`pandas.Series.to_period(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-series-to-pickle"></a>

## [`pandas.Series.to_pickle`](../../reference/series.md#series-to-pickle)

- [ ] <a id="series-to-pickle-compression-bz2"></a>`pandas.Series.to_pickle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="series-to-pickle-compression-gzip"></a>`pandas.Series.to_pickle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="series-to-pickle-compression-infer"></a>`pandas.Series.to_pickle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="series-to-pickle-compression-tar"></a>`pandas.Series.to_pickle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="series-to-pickle-compression-xz"></a>`pandas.Series.to_pickle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="series-to-pickle-compression-zip"></a>`pandas.Series.to_pickle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="series-to-pickle-compression-zstd"></a>`pandas.Series.to_pickle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation

<a id="section-pandas-series-to-sql"></a>

## [`pandas.Series.to_sql`](../../reference/series.md#series-to-sql)

- [ ] <a id="series-to-sql-if-exists-append"></a>`pandas.Series.to_sql(if_exists='append')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-to-sql-if-exists-delete-rows"></a>`pandas.Series.to_sql(if_exists='delete_rows')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-to-sql-if-exists-fail"></a>`pandas.Series.to_sql(if_exists='fail')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-to-sql-if-exists-replace"></a>`pandas.Series.to_sql(if_exists='replace')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="series-to-sql-index-false"></a>`pandas.Series.to_sql(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="series-to-sql-index-true"></a>`pandas.Series.to_sql(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="series-to-sql-method-multi"></a>`pandas.Series.to_sql(method='multi')` Use an isolated transaction. Check identifier quoting, type mapping, index columns, conflict handling and rollback. annotation, manual, manual list
- [ ] <a id="series-to-sql-method-none"></a>`pandas.Series.to_sql(method=None)` Use an isolated transaction. Check identifier quoting, type mapping, index columns, conflict handling and rollback. annotation, manual

<a id="section-pandas-series-to-string"></a>

## [`pandas.Series.to_string`](../../reference/series.md#series-to-string)

- [ ] <a id="series-to-string-dtype-false"></a>`pandas.Series.to_string(dtype=False)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, boolean default, manual
- [ ] <a id="series-to-string-dtype-true"></a>`pandas.Series.to_string(dtype=True)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, boolean default, manual
- [ ] <a id="series-to-string-header-false"></a>`pandas.Series.to_string(header=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-string-header-true"></a>`pandas.Series.to_string(header=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-string-index-false"></a>`pandas.Series.to_string(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-string-index-true"></a>`pandas.Series.to_string(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-string-length-false"></a>`pandas.Series.to_string(length=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-string-length-true"></a>`pandas.Series.to_string(length=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="series-to-string-name-false"></a>`pandas.Series.to_string(name=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-to-string-name-true"></a>`pandas.Series.to_string(name=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-series-to-timestamp"></a>

## [`pandas.Series.to_timestamp`](../../reference/series.md#series-to-timestamp)

- [ ] <a id="series-to-timestamp-copy-false"></a>`pandas.Series.to_timestamp(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-to-timestamp-copy-true"></a>`pandas.Series.to_timestamp(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-to-timestamp-how-e"></a>`pandas.Series.to_timestamp(how='e')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="series-to-timestamp-how-end"></a>`pandas.Series.to_timestamp(how='end')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="series-to-timestamp-how-s"></a>`pandas.Series.to_timestamp(how='s')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="series-to-timestamp-how-start"></a>`pandas.Series.to_timestamp(how='start')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual

<a id="section-pandas-series-transform"></a>

## [`pandas.Series.transform`](../../reference/series.md#series-transform)

- [ ] <a id="series-transform-axis-columns"></a>`pandas.Series.transform(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-transform-axis-index"></a>`pandas.Series.transform(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-transform-axis-rows"></a>`pandas.Series.transform(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-transform-axis-0"></a>`pandas.Series.transform(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-truediv"></a>

## [`pandas.Series.truediv`](../../reference/series.md#series-truediv)

- [ ] <a id="series-truediv-axis-columns"></a>`pandas.Series.truediv(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-truediv-axis-index"></a>`pandas.Series.truediv(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-truediv-axis-rows"></a>`pandas.Series.truediv(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-truediv-axis-0"></a>`pandas.Series.truediv(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-series-truncate"></a>

## [`pandas.Series.truncate`](../../reference/series.md#series-truncate)

- [ ] <a id="series-truncate-axis-columns"></a>`pandas.Series.truncate(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-truncate-axis-index"></a>`pandas.Series.truncate(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-truncate-axis-rows"></a>`pandas.Series.truncate(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-truncate-axis-0"></a>`pandas.Series.truncate(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-truncate-axis-1"></a>`pandas.Series.truncate(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-truncate-axis-none"></a>`pandas.Series.truncate(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-truncate-copy-false"></a>`pandas.Series.truncate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-truncate-copy-true"></a>`pandas.Series.truncate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-series-tz-convert"></a>

## [`pandas.Series.tz_convert`](../../reference/series.md#series-tz-convert)

- [ ] <a id="series-tz-convert-axis-columns"></a>`pandas.Series.tz_convert(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-tz-convert-axis-index"></a>`pandas.Series.tz_convert(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-tz-convert-axis-rows"></a>`pandas.Series.tz_convert(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-tz-convert-axis-0"></a>`pandas.Series.tz_convert(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-tz-convert-axis-1"></a>`pandas.Series.tz_convert(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-tz-convert-copy-false"></a>`pandas.Series.tz_convert(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-tz-convert-copy-true"></a>`pandas.Series.tz_convert(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-series-tz-localize"></a>

## [`pandas.Series.tz_localize`](../../reference/series.md#series-tz-localize)

- [ ] <a id="series-tz-localize-ambiguous-nat"></a>`pandas.Series.tz_localize(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-tz-localize-ambiguous-infer"></a>`pandas.Series.tz_localize(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="series-tz-localize-ambiguous-raise"></a>`pandas.Series.tz_localize(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="series-tz-localize-ambiguous-false"></a>`pandas.Series.tz_localize(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="series-tz-localize-ambiguous-true"></a>`pandas.Series.tz_localize(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="series-tz-localize-axis-columns"></a>`pandas.Series.tz_localize(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-tz-localize-axis-index"></a>`pandas.Series.tz_localize(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-tz-localize-axis-rows"></a>`pandas.Series.tz_localize(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-tz-localize-axis-0"></a>`pandas.Series.tz_localize(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-tz-localize-axis-1"></a>`pandas.Series.tz_localize(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-tz-localize-copy-false"></a>`pandas.Series.tz_localize(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-tz-localize-copy-true"></a>`pandas.Series.tz_localize(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="series-tz-localize-nonexistent-nat"></a>`pandas.Series.tz_localize(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="series-tz-localize-nonexistent-raise"></a>`pandas.Series.tz_localize(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="series-tz-localize-nonexistent-shift-backward"></a>`pandas.Series.tz_localize(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="series-tz-localize-nonexistent-shift-forward"></a>`pandas.Series.tz_localize(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list

<a id="section-pandas-series-unstack"></a>

## [`pandas.Series.unstack`](../../reference/series.md#series-unstack)

- [ ] <a id="series-unstack-sort-false"></a>`pandas.Series.unstack(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="series-unstack-sort-true"></a>`pandas.Series.unstack(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-series-value-counts"></a>

## [`pandas.Series.value_counts`](../../reference/series.md#series-value-counts)

- [ ] <a id="series-value-counts-ascending-false"></a>`pandas.Series.value_counts(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="series-value-counts-ascending-true"></a>`pandas.Series.value_counts(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="series-value-counts-dropna-false"></a>`pandas.Series.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="series-value-counts-dropna-true"></a>`pandas.Series.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="series-value-counts-normalize-false"></a>`pandas.Series.value_counts(normalize=False)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default, manual
- [ ] <a id="series-value-counts-normalize-true"></a>`pandas.Series.value_counts(normalize=True)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default, manual
- [ ] <a id="series-value-counts-sort-false"></a>`pandas.Series.value_counts(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="series-value-counts-sort-true"></a>`pandas.Series.value_counts(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-series-var"></a>

## [`pandas.Series.var`](../../reference/series.md#series-var)

- [ ] <a id="series-var-axis-columns"></a>`pandas.Series.var(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-var-axis-index"></a>`pandas.Series.var(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-var-axis-rows"></a>`pandas.Series.var(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-var-axis-0"></a>`pandas.Series.var(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-var-axis-none"></a>`pandas.Series.var(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-var-numeric-only-false"></a>`pandas.Series.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-var-numeric-only-true"></a>`pandas.Series.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="series-var-skipna-false"></a>`pandas.Series.var(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="series-var-skipna-true"></a>`pandas.Series.var(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-series-where"></a>

## [`pandas.Series.where`](../../reference/series.md#series-where)

- [ ] <a id="series-where-axis-columns"></a>`pandas.Series.where(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-where-axis-index"></a>`pandas.Series.where(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-where-axis-rows"></a>`pandas.Series.where(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-where-axis-none"></a>`pandas.Series.where(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-where-cond-false"></a>`pandas.Series.where(cond=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-where-cond-true"></a>`pandas.Series.where(cond=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="series-where-inplace-false"></a>`pandas.Series.where(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="series-where-inplace-true"></a>`pandas.Series.where(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual

<a id="section-pandas-series-xs"></a>

## [`pandas.Series.xs`](../../reference/series.md#series-xs)

- [ ] <a id="series-xs-axis-columns"></a>`pandas.Series.xs(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-xs-axis-index"></a>`pandas.Series.xs(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="series-xs-axis-rows"></a>`pandas.Series.xs(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-xs-axis-0"></a>`pandas.Series.xs(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-xs-axis-1"></a>`pandas.Series.xs(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="series-xs-drop-level-false"></a>`pandas.Series.xs(drop_level=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="series-xs-drop-level-true"></a>`pandas.Series.xs(drop_level=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
