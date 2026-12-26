# Parameter choices for DataFrame

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

<a id="section-pandas-dataframe"></a>

## [`pandas.DataFrame`](../../reference/frame.md#dataframe)

- [ ] <a id="dataframe-copy-false"></a>`pandas.DataFrame(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-copy-none"></a>`pandas.DataFrame(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="dataframe-copy-true"></a>`pandas.DataFrame(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-dataframe-dataframe"></a>

## [`pandas.DataFrame.__dataframe__`](../../reference/frame.md#dataframe-dataframe)

- [ ] <a id="dataframe-dataframe-allow-copy-false"></a>`pandas.DataFrame.__dataframe__(allow_copy=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-dataframe-allow-copy-true"></a>`pandas.DataFrame.__dataframe__(allow_copy=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-dataframe-nan-as-null-false"></a>`pandas.DataFrame.__dataframe__(nan_as_null=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-dataframe-nan-as-null-true"></a>`pandas.DataFrame.__dataframe__(nan_as_null=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-add"></a>

## [`pandas.DataFrame.add`](../../reference/frame.md#dataframe-add-2)

- [ ] <a id="dataframe-add-axis-columns"></a>`pandas.DataFrame.add(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-add-axis-index"></a>`pandas.DataFrame.add(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-add-axis-rows"></a>`pandas.DataFrame.add(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-add-axis-0"></a>`pandas.DataFrame.add(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-add-axis-1"></a>`pandas.DataFrame.add(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-add-prefix"></a>

## [`pandas.DataFrame.add_prefix`](../../reference/frame.md#dataframe-add-prefix)

- [ ] <a id="dataframe-add-prefix-axis-columns"></a>`pandas.DataFrame.add_prefix(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-add-prefix-axis-index"></a>`pandas.DataFrame.add_prefix(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-add-prefix-axis-rows"></a>`pandas.DataFrame.add_prefix(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-add-prefix-axis-0"></a>`pandas.DataFrame.add_prefix(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-add-prefix-axis-1"></a>`pandas.DataFrame.add_prefix(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-add-prefix-axis-none"></a>`pandas.DataFrame.add_prefix(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual

<a id="section-pandas-dataframe-add-suffix"></a>

## [`pandas.DataFrame.add_suffix`](../../reference/frame.md#dataframe-add-suffix)

- [ ] <a id="dataframe-add-suffix-axis-columns"></a>`pandas.DataFrame.add_suffix(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-add-suffix-axis-index"></a>`pandas.DataFrame.add_suffix(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-add-suffix-axis-rows"></a>`pandas.DataFrame.add_suffix(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-add-suffix-axis-0"></a>`pandas.DataFrame.add_suffix(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-add-suffix-axis-1"></a>`pandas.DataFrame.add_suffix(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-add-suffix-axis-none"></a>`pandas.DataFrame.add_suffix(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual

<a id="section-pandas-dataframe-agg"></a>

## [`pandas.DataFrame.agg`](../../reference/frame.md#dataframe-agg)

- [ ] <a id="dataframe-agg-axis-columns"></a>`pandas.DataFrame.agg(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-agg-axis-index"></a>`pandas.DataFrame.agg(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-agg-axis-rows"></a>`pandas.DataFrame.agg(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-agg-axis-0"></a>`pandas.DataFrame.agg(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-agg-axis-1"></a>`pandas.DataFrame.agg(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-aggregate"></a>

## [`pandas.DataFrame.aggregate`](../../reference/frame.md#dataframe-aggregate)

- [ ] <a id="dataframe-aggregate-axis-columns"></a>`pandas.DataFrame.aggregate(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-aggregate-axis-index"></a>`pandas.DataFrame.aggregate(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-aggregate-axis-rows"></a>`pandas.DataFrame.aggregate(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-aggregate-axis-0"></a>`pandas.DataFrame.aggregate(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-aggregate-axis-1"></a>`pandas.DataFrame.aggregate(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-align"></a>

## [`pandas.DataFrame.align`](../../reference/frame.md#dataframe-align)

- [ ] <a id="dataframe-align-axis-columns"></a>`pandas.DataFrame.align(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-align-axis-index"></a>`pandas.DataFrame.align(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-align-axis-rows"></a>`pandas.DataFrame.align(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-align-axis-none"></a>`pandas.DataFrame.align(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-align-copy-false"></a>`pandas.DataFrame.align(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-align-copy-true"></a>`pandas.DataFrame.align(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-align-join-inner"></a>`pandas.DataFrame.align(join='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-align-join-left"></a>`pandas.DataFrame.align(join='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-align-join-outer"></a>`pandas.DataFrame.align(join='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-align-join-right"></a>`pandas.DataFrame.align(join='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual

<a id="section-pandas-dataframe-all"></a>

## [`pandas.DataFrame.all`](../../reference/frame.md#dataframe-all)

- [ ] <a id="dataframe-all-axis-columns"></a>`pandas.DataFrame.all(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-all-axis-index"></a>`pandas.DataFrame.all(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-all-axis-rows"></a>`pandas.DataFrame.all(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-all-axis-0"></a>`pandas.DataFrame.all(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-all-axis-1"></a>`pandas.DataFrame.all(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-all-axis-none"></a>`pandas.DataFrame.all(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-all-bool-only-false"></a>`pandas.DataFrame.all(bool_only=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-all-bool-only-true"></a>`pandas.DataFrame.all(bool_only=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-all-skipna-false"></a>`pandas.DataFrame.all(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-all-skipna-true"></a>`pandas.DataFrame.all(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual

<a id="section-pandas-dataframe-any"></a>

## [`pandas.DataFrame.any`](../../reference/frame.md#dataframe-any)

- [ ] <a id="dataframe-any-axis-columns"></a>`pandas.DataFrame.any(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-any-axis-index"></a>`pandas.DataFrame.any(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-any-axis-rows"></a>`pandas.DataFrame.any(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-any-axis-0"></a>`pandas.DataFrame.any(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-any-axis-1"></a>`pandas.DataFrame.any(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-any-axis-none"></a>`pandas.DataFrame.any(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-any-bool-only-false"></a>`pandas.DataFrame.any(bool_only=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-any-bool-only-true"></a>`pandas.DataFrame.any(bool_only=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-any-skipna-false"></a>`pandas.DataFrame.any(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-any-skipna-true"></a>`pandas.DataFrame.any(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual

<a id="section-pandas-dataframe-apply"></a>

## [`pandas.DataFrame.apply`](../../reference/frame.md#dataframe-apply)

- [ ] <a id="dataframe-apply-axis-columns"></a>`pandas.DataFrame.apply(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-apply-axis-index"></a>`pandas.DataFrame.apply(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-apply-axis-rows"></a>`pandas.DataFrame.apply(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-apply-axis-0"></a>`pandas.DataFrame.apply(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-apply-axis-1"></a>`pandas.DataFrame.apply(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-apply-by-row-compat"></a>`pandas.DataFrame.apply(by_row='compat')` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, manual
- [ ] <a id="dataframe-apply-by-row-false"></a>`pandas.DataFrame.apply(by_row=False)` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation
- [ ] <a id="dataframe-apply-engine-numba"></a>`pandas.DataFrame.apply(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual
- [ ] <a id="dataframe-apply-engine-python"></a>`pandas.DataFrame.apply(engine='python')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual
- [ ] <a id="dataframe-apply-engine-none"></a>`pandas.DataFrame.apply(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="dataframe-apply-raw-false"></a>`pandas.DataFrame.apply(raw=False)` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, boolean default, manual
- [ ] <a id="dataframe-apply-raw-true"></a>`pandas.DataFrame.apply(raw=True)` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, boolean default, manual
- [ ] <a id="dataframe-apply-result-type-broadcast"></a>`pandas.DataFrame.apply(result_type='broadcast')` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, manual, manual list
- [ ] <a id="dataframe-apply-result-type-expand"></a>`pandas.DataFrame.apply(result_type='expand')` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, manual, manual list
- [ ] <a id="dataframe-apply-result-type-reduce"></a>`pandas.DataFrame.apply(result_type='reduce')` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, manual, manual list
- [ ] <a id="dataframe-apply-result-type-none"></a>`pandas.DataFrame.apply(result_type=None)` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, manual

<a id="section-pandas-dataframe-asfreq"></a>

## [`pandas.DataFrame.asfreq`](../../reference/frame.md#dataframe-asfreq)

- [ ] <a id="dataframe-asfreq-how-e"></a>`pandas.DataFrame.asfreq(how='e')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-asfreq-how-end"></a>`pandas.DataFrame.asfreq(how='end')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-asfreq-how-s"></a>`pandas.DataFrame.asfreq(how='s')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-asfreq-how-start"></a>`pandas.DataFrame.asfreq(how='start')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-asfreq-how-none"></a>`pandas.DataFrame.asfreq(how=None)` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="dataframe-asfreq-method-backfill"></a>`pandas.DataFrame.asfreq(method='backfill')` Trace the selected timestamps and distinguish existing missing values from gaps introduced by alignment. annotation, manual, manual list
- [ ] <a id="dataframe-asfreq-method-bfill"></a>`pandas.DataFrame.asfreq(method='bfill')` Trace the selected timestamps and distinguish existing missing values from gaps introduced by alignment. annotation, manual
- [ ] <a id="dataframe-asfreq-method-ffill"></a>`pandas.DataFrame.asfreq(method='ffill')` Trace the selected timestamps and distinguish existing missing values from gaps introduced by alignment. annotation, manual
- [ ] <a id="dataframe-asfreq-method-pad"></a>`pandas.DataFrame.asfreq(method='pad')` Trace the selected timestamps and distinguish existing missing values from gaps introduced by alignment. annotation, manual, manual list
- [ ] <a id="dataframe-asfreq-method-none"></a>`pandas.DataFrame.asfreq(method=None)` Trace the selected timestamps and distinguish existing missing values from gaps introduced by alignment. annotation
- [ ] <a id="dataframe-asfreq-normalize-false"></a>`pandas.DataFrame.asfreq(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. annotation, boolean default, manual
- [ ] <a id="dataframe-asfreq-normalize-true"></a>`pandas.DataFrame.asfreq(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. annotation, boolean default, manual

<a id="section-pandas-dataframe-astype"></a>

## [`pandas.DataFrame.astype`](../../reference/frame.md#dataframe-astype)

- [ ] <a id="dataframe-astype-copy-false"></a>`pandas.DataFrame.astype(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-astype-copy-true"></a>`pandas.DataFrame.astype(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-astype-errors-ignore"></a>`pandas.DataFrame.astype(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, manual
- [ ] <a id="dataframe-astype-errors-raise"></a>`pandas.DataFrame.astype(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, manual

<a id="section-pandas-dataframe-at-time"></a>

## [`pandas.DataFrame.at_time`](../../reference/frame.md#dataframe-at-time)

- [ ] <a id="dataframe-at-time-asof-false"></a>`pandas.DataFrame.at_time(asof=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-at-time-asof-true"></a>`pandas.DataFrame.at_time(asof=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-at-time-axis-columns"></a>`pandas.DataFrame.at_time(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-at-time-axis-index"></a>`pandas.DataFrame.at_time(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-at-time-axis-rows"></a>`pandas.DataFrame.at_time(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-at-time-axis-0"></a>`pandas.DataFrame.at_time(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-at-time-axis-1"></a>`pandas.DataFrame.at_time(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-at-time-axis-none"></a>`pandas.DataFrame.at_time(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation

<a id="section-pandas-dataframe-between-time"></a>

## [`pandas.DataFrame.between_time`](../../reference/frame.md#dataframe-between-time)

- [ ] <a id="dataframe-between-time-axis-columns"></a>`pandas.DataFrame.between_time(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-between-time-axis-index"></a>`pandas.DataFrame.between_time(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-between-time-axis-rows"></a>`pandas.DataFrame.between_time(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-between-time-axis-0"></a>`pandas.DataFrame.between_time(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-between-time-axis-1"></a>`pandas.DataFrame.between_time(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-between-time-axis-none"></a>`pandas.DataFrame.between_time(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-between-time-inclusive-both"></a>`pandas.DataFrame.between_time(inclusive='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="dataframe-between-time-inclusive-left"></a>`pandas.DataFrame.between_time(inclusive='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="dataframe-between-time-inclusive-neither"></a>`pandas.DataFrame.between_time(inclusive='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="dataframe-between-time-inclusive-right"></a>`pandas.DataFrame.between_time(inclusive='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual

<a id="section-pandas-dataframe-bfill"></a>

## [`pandas.DataFrame.bfill`](../../reference/frame.md#dataframe-bfill)

- [ ] <a id="dataframe-bfill-axis-columns"></a>`pandas.DataFrame.bfill(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-bfill-axis-index"></a>`pandas.DataFrame.bfill(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-bfill-axis-rows"></a>`pandas.DataFrame.bfill(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-bfill-axis-0"></a>`pandas.DataFrame.bfill(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-bfill-axis-1"></a>`pandas.DataFrame.bfill(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-bfill-axis-none"></a>`pandas.DataFrame.bfill(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-bfill-inplace-false"></a>`pandas.DataFrame.bfill(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="dataframe-bfill-inplace-true"></a>`pandas.DataFrame.bfill(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="dataframe-bfill-limit-area-inside"></a>`pandas.DataFrame.bfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual, manual list
- [ ] <a id="dataframe-bfill-limit-area-outside"></a>`pandas.DataFrame.bfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual, manual list
- [ ] <a id="dataframe-bfill-limit-area-none"></a>`pandas.DataFrame.bfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual

<a id="section-pandas-dataframe-boxplot"></a>

## [`pandas.DataFrame.boxplot`](../../reference/frame.md#dataframe-boxplot)

- [ ] <a id="dataframe-boxplot-grid-false"></a>`pandas.DataFrame.boxplot(grid=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-boxplot-grid-true"></a>`pandas.DataFrame.boxplot(grid=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-boxplot-return-type-axes"></a>`pandas.DataFrame.boxplot(return_type='axes')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list
- [ ] <a id="dataframe-boxplot-return-type-both"></a>`pandas.DataFrame.boxplot(return_type='both')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list
- [ ] <a id="dataframe-boxplot-return-type-dict"></a>`pandas.DataFrame.boxplot(return_type='dict')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list

<a id="section-pandas-dataframe-clip"></a>

## [`pandas.DataFrame.clip`](../../reference/frame.md#dataframe-clip)

- [ ] <a id="dataframe-clip-axis-columns"></a>`pandas.DataFrame.clip(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-clip-axis-index"></a>`pandas.DataFrame.clip(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-clip-axis-rows"></a>`pandas.DataFrame.clip(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-clip-axis-0"></a>`pandas.DataFrame.clip(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-clip-axis-1"></a>`pandas.DataFrame.clip(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-clip-axis-none"></a>`pandas.DataFrame.clip(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-clip-inplace-false"></a>`pandas.DataFrame.clip(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="dataframe-clip-inplace-true"></a>`pandas.DataFrame.clip(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual

<a id="section-pandas-dataframe-combine"></a>

## [`pandas.DataFrame.combine`](../../reference/frame.md#dataframe-combine)

- [ ] <a id="dataframe-combine-overwrite-false"></a>`pandas.DataFrame.combine(overwrite=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-combine-overwrite-true"></a>`pandas.DataFrame.combine(overwrite=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-compare"></a>

## [`pandas.DataFrame.compare`](../../reference/frame.md#dataframe-compare)

- [ ] <a id="dataframe-compare-align-axis-columns"></a>`pandas.DataFrame.compare(align_axis='columns')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-compare-align-axis-index"></a>`pandas.DataFrame.compare(align_axis='index')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-compare-align-axis-rows"></a>`pandas.DataFrame.compare(align_axis='rows')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-compare-align-axis-0"></a>`pandas.DataFrame.compare(align_axis=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="dataframe-compare-align-axis-1"></a>`pandas.DataFrame.compare(align_axis=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="dataframe-compare-keep-equal-false"></a>`pandas.DataFrame.compare(keep_equal=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-compare-keep-equal-true"></a>`pandas.DataFrame.compare(keep_equal=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-compare-keep-shape-false"></a>`pandas.DataFrame.compare(keep_shape=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-compare-keep-shape-true"></a>`pandas.DataFrame.compare(keep_shape=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-convert-dtypes"></a>

## [`pandas.DataFrame.convert_dtypes`](../../reference/frame.md#dataframe-convert-dtypes)

- [ ] <a id="dataframe-convert-dtypes-convert-boolean-false"></a>`pandas.DataFrame.convert_dtypes(convert_boolean=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-convert-dtypes-convert-boolean-true"></a>`pandas.DataFrame.convert_dtypes(convert_boolean=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-convert-dtypes-convert-floating-false"></a>`pandas.DataFrame.convert_dtypes(convert_floating=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-convert-dtypes-convert-floating-true"></a>`pandas.DataFrame.convert_dtypes(convert_floating=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-convert-dtypes-convert-integer-false"></a>`pandas.DataFrame.convert_dtypes(convert_integer=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-convert-dtypes-convert-integer-true"></a>`pandas.DataFrame.convert_dtypes(convert_integer=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-convert-dtypes-convert-string-false"></a>`pandas.DataFrame.convert_dtypes(convert_string=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-convert-dtypes-convert-string-true"></a>`pandas.DataFrame.convert_dtypes(convert_string=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-convert-dtypes-dtype-backend-numpy-nullable"></a>`pandas.DataFrame.convert_dtypes(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="dataframe-convert-dtypes-dtype-backend-pyarrow"></a>`pandas.DataFrame.convert_dtypes(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="dataframe-convert-dtypes-infer-objects-false"></a>`pandas.DataFrame.convert_dtypes(infer_objects=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-convert-dtypes-infer-objects-true"></a>`pandas.DataFrame.convert_dtypes(infer_objects=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual

<a id="section-pandas-dataframe-copy"></a>

## [`pandas.DataFrame.copy`](../../reference/frame.md#dataframe-copy)

- [ ] <a id="dataframe-copy-deep-false"></a>`pandas.DataFrame.copy(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="dataframe-copy-deep-true"></a>`pandas.DataFrame.copy(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-dataframe-corr"></a>

## [`pandas.DataFrame.corr`](../../reference/frame.md#dataframe-corr)

- [ ] <a id="dataframe-corr-method-kendall"></a>`pandas.DataFrame.corr(method='kendall')` Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual
- [ ] <a id="dataframe-corr-method-pearson"></a>`pandas.DataFrame.corr(method='pearson')` Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual
- [ ] <a id="dataframe-corr-method-spearman"></a>`pandas.DataFrame.corr(method='spearman')` Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual
- [ ] <a id="dataframe-corr-numeric-only-false"></a>`pandas.DataFrame.corr(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-corr-numeric-only-true"></a>`pandas.DataFrame.corr(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-dataframe-corrwith"></a>

## [`pandas.DataFrame.corrwith`](../../reference/frame.md#dataframe-corrwith)

- [ ] <a id="dataframe-corrwith-axis-columns"></a>`pandas.DataFrame.corrwith(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-corrwith-axis-index"></a>`pandas.DataFrame.corrwith(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-corrwith-axis-rows"></a>`pandas.DataFrame.corrwith(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-corrwith-axis-0"></a>`pandas.DataFrame.corrwith(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-corrwith-axis-1"></a>`pandas.DataFrame.corrwith(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-corrwith-drop-false"></a>`pandas.DataFrame.corrwith(drop=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-corrwith-drop-true"></a>`pandas.DataFrame.corrwith(drop=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-corrwith-method-kendall"></a>`pandas.DataFrame.corrwith(method='kendall')` Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual
- [ ] <a id="dataframe-corrwith-method-pearson"></a>`pandas.DataFrame.corrwith(method='pearson')` Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual
- [ ] <a id="dataframe-corrwith-method-spearman"></a>`pandas.DataFrame.corrwith(method='spearman')` Recompute pairwise coefficients on the jointly valid rows. Check alignment, constant columns and positive rescaling. annotation, manual
- [ ] <a id="dataframe-corrwith-numeric-only-false"></a>`pandas.DataFrame.corrwith(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-corrwith-numeric-only-true"></a>`pandas.DataFrame.corrwith(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-dataframe-count"></a>

## [`pandas.DataFrame.count`](../../reference/frame.md#dataframe-count)

- [ ] <a id="dataframe-count-axis-columns"></a>`pandas.DataFrame.count(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-count-axis-index"></a>`pandas.DataFrame.count(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-count-axis-rows"></a>`pandas.DataFrame.count(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-count-axis-0"></a>`pandas.DataFrame.count(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-count-axis-1"></a>`pandas.DataFrame.count(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-count-numeric-only-false"></a>`pandas.DataFrame.count(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-count-numeric-only-true"></a>`pandas.DataFrame.count(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-dataframe-cov"></a>

## [`pandas.DataFrame.cov`](../../reference/frame.md#dataframe-cov)

- [ ] <a id="dataframe-cov-numeric-only-false"></a>`pandas.DataFrame.cov(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-cov-numeric-only-true"></a>`pandas.DataFrame.cov(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-dataframe-cummax"></a>

## [`pandas.DataFrame.cummax`](../../reference/frame.md#dataframe-cummax)

- [ ] <a id="dataframe-cummax-axis-columns"></a>`pandas.DataFrame.cummax(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-cummax-axis-index"></a>`pandas.DataFrame.cummax(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-cummax-axis-rows"></a>`pandas.DataFrame.cummax(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-cummax-axis-0"></a>`pandas.DataFrame.cummax(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-cummax-axis-1"></a>`pandas.DataFrame.cummax(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-cummax-numeric-only-false"></a>`pandas.DataFrame.cummax(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-cummax-numeric-only-true"></a>`pandas.DataFrame.cummax(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-cummax-skipna-false"></a>`pandas.DataFrame.cummax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="dataframe-cummax-skipna-true"></a>`pandas.DataFrame.cummax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-dataframe-cummin"></a>

## [`pandas.DataFrame.cummin`](../../reference/frame.md#dataframe-cummin)

- [ ] <a id="dataframe-cummin-axis-columns"></a>`pandas.DataFrame.cummin(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-cummin-axis-index"></a>`pandas.DataFrame.cummin(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-cummin-axis-rows"></a>`pandas.DataFrame.cummin(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-cummin-axis-0"></a>`pandas.DataFrame.cummin(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-cummin-axis-1"></a>`pandas.DataFrame.cummin(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-cummin-numeric-only-false"></a>`pandas.DataFrame.cummin(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-cummin-numeric-only-true"></a>`pandas.DataFrame.cummin(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-cummin-skipna-false"></a>`pandas.DataFrame.cummin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="dataframe-cummin-skipna-true"></a>`pandas.DataFrame.cummin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-dataframe-cumprod"></a>

## [`pandas.DataFrame.cumprod`](../../reference/frame.md#dataframe-cumprod)

- [ ] <a id="dataframe-cumprod-axis-columns"></a>`pandas.DataFrame.cumprod(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-cumprod-axis-index"></a>`pandas.DataFrame.cumprod(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-cumprod-axis-rows"></a>`pandas.DataFrame.cumprod(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-cumprod-axis-0"></a>`pandas.DataFrame.cumprod(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-cumprod-axis-1"></a>`pandas.DataFrame.cumprod(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-cumprod-numeric-only-false"></a>`pandas.DataFrame.cumprod(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-cumprod-numeric-only-true"></a>`pandas.DataFrame.cumprod(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-cumprod-skipna-false"></a>`pandas.DataFrame.cumprod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="dataframe-cumprod-skipna-true"></a>`pandas.DataFrame.cumprod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-dataframe-cumsum"></a>

## [`pandas.DataFrame.cumsum`](../../reference/frame.md#dataframe-cumsum)

- [ ] <a id="dataframe-cumsum-axis-columns"></a>`pandas.DataFrame.cumsum(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-cumsum-axis-index"></a>`pandas.DataFrame.cumsum(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-cumsum-axis-rows"></a>`pandas.DataFrame.cumsum(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-cumsum-axis-0"></a>`pandas.DataFrame.cumsum(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-cumsum-axis-1"></a>`pandas.DataFrame.cumsum(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-cumsum-numeric-only-false"></a>`pandas.DataFrame.cumsum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-cumsum-numeric-only-true"></a>`pandas.DataFrame.cumsum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-cumsum-skipna-false"></a>`pandas.DataFrame.cumsum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="dataframe-cumsum-skipna-true"></a>`pandas.DataFrame.cumsum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-dataframe-describe"></a>

## [`pandas.DataFrame.describe`](../../reference/frame.md#dataframe-describe)

- [ ] <a id="dataframe-describe-include-all"></a>`pandas.DataFrame.describe(include='all')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list

<a id="section-pandas-dataframe-diff"></a>

## [`pandas.DataFrame.diff`](../../reference/frame.md#dataframe-diff)

- [ ] <a id="dataframe-diff-axis-columns"></a>`pandas.DataFrame.diff(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-diff-axis-index"></a>`pandas.DataFrame.diff(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-diff-axis-rows"></a>`pandas.DataFrame.diff(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-diff-axis-0"></a>`pandas.DataFrame.diff(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-diff-axis-1"></a>`pandas.DataFrame.diff(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-div"></a>

## [`pandas.DataFrame.div`](../../reference/frame.md#dataframe-div)

- [ ] <a id="dataframe-div-axis-columns"></a>`pandas.DataFrame.div(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-div-axis-index"></a>`pandas.DataFrame.div(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-div-axis-rows"></a>`pandas.DataFrame.div(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-div-axis-0"></a>`pandas.DataFrame.div(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-div-axis-1"></a>`pandas.DataFrame.div(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-drop"></a>

## [`pandas.DataFrame.drop`](../../reference/frame.md#dataframe-drop)

- [ ] <a id="dataframe-drop-axis-columns"></a>`pandas.DataFrame.drop(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-drop-axis-index"></a>`pandas.DataFrame.drop(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-drop-axis-rows"></a>`pandas.DataFrame.drop(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-drop-axis-0"></a>`pandas.DataFrame.drop(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-drop-axis-1"></a>`pandas.DataFrame.drop(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-drop-errors-ignore"></a>`pandas.DataFrame.drop(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration, manual
- [ ] <a id="dataframe-drop-errors-raise"></a>`pandas.DataFrame.drop(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration, manual
- [ ] <a id="dataframe-drop-inplace-false"></a>`pandas.DataFrame.drop(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-drop-inplace-true"></a>`pandas.DataFrame.drop(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual

<a id="section-pandas-dataframe-drop-duplicates"></a>

## [`pandas.DataFrame.drop_duplicates`](../../reference/frame.md#dataframe-drop-duplicates)

- [ ] <a id="dataframe-drop-duplicates-ignore-index-false"></a>`pandas.DataFrame.drop_duplicates(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-drop-duplicates-ignore-index-true"></a>`pandas.DataFrame.drop_duplicates(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-drop-duplicates-inplace-false"></a>`pandas.DataFrame.drop_duplicates(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-drop-duplicates-inplace-true"></a>`pandas.DataFrame.drop_duplicates(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-drop-duplicates-keep-first"></a>`pandas.DataFrame.drop_duplicates(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, declaration, manual, manual list
- [ ] <a id="dataframe-drop-duplicates-keep-last"></a>`pandas.DataFrame.drop_duplicates(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, declaration, manual, manual list
- [ ] <a id="dataframe-drop-duplicates-keep-false"></a>`pandas.DataFrame.drop_duplicates(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, declaration, manual

<a id="section-pandas-dataframe-droplevel"></a>

## [`pandas.DataFrame.droplevel`](../../reference/frame.md#dataframe-droplevel)

- [ ] <a id="dataframe-droplevel-axis-columns"></a>`pandas.DataFrame.droplevel(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-droplevel-axis-index"></a>`pandas.DataFrame.droplevel(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-droplevel-axis-rows"></a>`pandas.DataFrame.droplevel(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-droplevel-axis-0"></a>`pandas.DataFrame.droplevel(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-droplevel-axis-1"></a>`pandas.DataFrame.droplevel(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-dropna"></a>

## [`pandas.DataFrame.dropna`](../../reference/frame.md#dataframe-dropna)

- [ ] <a id="dataframe-dropna-axis-columns"></a>`pandas.DataFrame.dropna(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-dropna-axis-index"></a>`pandas.DataFrame.dropna(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-dropna-axis-rows"></a>`pandas.DataFrame.dropna(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-dropna-axis-0"></a>`pandas.DataFrame.dropna(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-dropna-axis-1"></a>`pandas.DataFrame.dropna(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-dropna-how-all"></a>`pandas.DataFrame.dropna(how='all')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration, manual, manual list
- [ ] <a id="dataframe-dropna-how-any"></a>`pandas.DataFrame.dropna(how='any')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, declaration, manual, manual list
- [ ] <a id="dataframe-dropna-ignore-index-false"></a>`pandas.DataFrame.dropna(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-dropna-ignore-index-true"></a>`pandas.DataFrame.dropna(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-dropna-inplace-false"></a>`pandas.DataFrame.dropna(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-dropna-inplace-true"></a>`pandas.DataFrame.dropna(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual

<a id="section-pandas-dataframe-duplicated"></a>

## [`pandas.DataFrame.duplicated`](../../reference/frame.md#dataframe-duplicated)

- [ ] <a id="dataframe-duplicated-keep-first"></a>`pandas.DataFrame.duplicated(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="dataframe-duplicated-keep-last"></a>`pandas.DataFrame.duplicated(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="dataframe-duplicated-keep-false"></a>`pandas.DataFrame.duplicated(keep=False)` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual

<a id="section-pandas-dataframe-eq"></a>

## [`pandas.DataFrame.eq`](../../reference/frame.md#dataframe-eq)

- [ ] <a id="dataframe-eq-axis-columns"></a>`pandas.DataFrame.eq(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-eq-axis-index"></a>`pandas.DataFrame.eq(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-eq-axis-rows"></a>`pandas.DataFrame.eq(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-eq-axis-0"></a>`pandas.DataFrame.eq(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-eq-axis-1"></a>`pandas.DataFrame.eq(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-eval"></a>

## [`pandas.DataFrame.eval`](../../reference/frame.md#dataframe-eval)

- [ ] <a id="dataframe-eval-engine-numexpr"></a>`pandas.DataFrame.eval(engine='numexpr')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. expression registry
- [ ] <a id="dataframe-eval-engine-python"></a>`pandas.DataFrame.eval(engine='python')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. expression registry
- [ ] <a id="dataframe-eval-engine-none"></a>`pandas.DataFrame.eval(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. engine selection, provider annotation
- [ ] <a id="dataframe-eval-inplace-false"></a>`pandas.DataFrame.eval(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-eval-inplace-true"></a>`pandas.DataFrame.eval(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-eval-parser-pandas"></a>`pandas.DataFrame.eval(parser='pandas')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. expression registry
- [ ] <a id="dataframe-eval-parser-python"></a>`pandas.DataFrame.eval(parser='python')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. expression registry

<a id="section-pandas-dataframe-ewm"></a>

## [`pandas.DataFrame.ewm`](../../reference/frame.md#dataframe-ewm)

- [ ] <a id="dataframe-ewm-adjust-false"></a>`pandas.DataFrame.ewm(adjust=False)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="dataframe-ewm-adjust-true"></a>`pandas.DataFrame.ewm(adjust=True)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="dataframe-ewm-ignore-na-false"></a>`pandas.DataFrame.ewm(ignore_na=False)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="dataframe-ewm-ignore-na-true"></a>`pandas.DataFrame.ewm(ignore_na=True)` Reconstruct decay weights across a gap and compare normalized results at each step. annotation, boolean default, manual
- [ ] <a id="dataframe-ewm-method-single"></a>`pandas.DataFrame.ewm(method='single')` Compute the weights explicitly. Compare adjusted and recursive updates across gaps, irregular times and missing observations. annotation, manual
- [ ] <a id="dataframe-ewm-method-table"></a>`pandas.DataFrame.ewm(method='table')` Compute the weights explicitly. Compare adjusted and recursive updates across gaps, irregular times and missing observations. annotation, manual

<a id="section-pandas-dataframe-expanding"></a>

## [`pandas.DataFrame.expanding`](../../reference/frame.md#dataframe-expanding)

- [ ] <a id="dataframe-expanding-method-single"></a>`pandas.DataFrame.expanding(method='single')` Compare every prefix with a direct calculation over valid entries. Check the first eligible output. annotation, manual
- [ ] <a id="dataframe-expanding-method-table"></a>`pandas.DataFrame.expanding(method='table')` Compare every prefix with a direct calculation over valid entries. Check the first eligible output. annotation, manual

<a id="section-pandas-dataframe-explode"></a>

## [`pandas.DataFrame.explode`](../../reference/frame.md#dataframe-explode)

- [ ] <a id="dataframe-explode-ignore-index-false"></a>`pandas.DataFrame.explode(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, manual
- [ ] <a id="dataframe-explode-ignore-index-true"></a>`pandas.DataFrame.explode(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, manual

<a id="section-pandas-dataframe-ffill"></a>

## [`pandas.DataFrame.ffill`](../../reference/frame.md#dataframe-ffill)

- [ ] <a id="dataframe-ffill-axis-columns"></a>`pandas.DataFrame.ffill(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-ffill-axis-index"></a>`pandas.DataFrame.ffill(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-ffill-axis-rows"></a>`pandas.DataFrame.ffill(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-ffill-axis-0"></a>`pandas.DataFrame.ffill(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-ffill-axis-1"></a>`pandas.DataFrame.ffill(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-ffill-axis-none"></a>`pandas.DataFrame.ffill(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-ffill-inplace-false"></a>`pandas.DataFrame.ffill(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="dataframe-ffill-inplace-true"></a>`pandas.DataFrame.ffill(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="dataframe-ffill-limit-area-inside"></a>`pandas.DataFrame.ffill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual, manual list
- [ ] <a id="dataframe-ffill-limit-area-outside"></a>`pandas.DataFrame.ffill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual, manual list
- [ ] <a id="dataframe-ffill-limit-area-none"></a>`pandas.DataFrame.ffill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual

<a id="section-pandas-dataframe-fillna"></a>

## [`pandas.DataFrame.fillna`](../../reference/frame.md#dataframe-fillna)

- [ ] <a id="dataframe-fillna-axis-columns"></a>`pandas.DataFrame.fillna(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-fillna-axis-index"></a>`pandas.DataFrame.fillna(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-fillna-axis-rows"></a>`pandas.DataFrame.fillna(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-fillna-axis-0"></a>`pandas.DataFrame.fillna(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-fillna-axis-1"></a>`pandas.DataFrame.fillna(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-fillna-axis-none"></a>`pandas.DataFrame.fillna(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-fillna-inplace-false"></a>`pandas.DataFrame.fillna(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="dataframe-fillna-inplace-true"></a>`pandas.DataFrame.fillna(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual

<a id="section-pandas-dataframe-filter"></a>

## [`pandas.DataFrame.filter`](../../reference/frame.md#dataframe-filter)

- [ ] <a id="dataframe-filter-axis-columns"></a>`pandas.DataFrame.filter(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-filter-axis-index"></a>`pandas.DataFrame.filter(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-filter-axis-rows"></a>`pandas.DataFrame.filter(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-filter-axis-0"></a>`pandas.DataFrame.filter(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-filter-axis-1"></a>`pandas.DataFrame.filter(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-filter-axis-none"></a>`pandas.DataFrame.filter(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-filter-na-raise"></a>`pandas.DataFrame.filter(na='raise')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-filter-na-false"></a>`pandas.DataFrame.filter(na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-filter-na-true"></a>`pandas.DataFrame.filter(na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-floordiv"></a>

## [`pandas.DataFrame.floordiv`](../../reference/frame.md#dataframe-floordiv)

- [ ] <a id="dataframe-floordiv-axis-columns"></a>`pandas.DataFrame.floordiv(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-floordiv-axis-index"></a>`pandas.DataFrame.floordiv(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-floordiv-axis-rows"></a>`pandas.DataFrame.floordiv(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-floordiv-axis-0"></a>`pandas.DataFrame.floordiv(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-floordiv-axis-1"></a>`pandas.DataFrame.floordiv(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-from-dict"></a>

## [`pandas.DataFrame.from_dict`](../../reference/frame.md#dataframe-from-dict)

- [ ] <a id="dataframe-from-dict-orient-columns"></a>`pandas.DataFrame.from_dict(orient='columns')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation, manual
- [ ] <a id="dataframe-from-dict-orient-index"></a>`pandas.DataFrame.from_dict(orient='index')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation, manual
- [ ] <a id="dataframe-from-dict-orient-tight"></a>`pandas.DataFrame.from_dict(orient='tight')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation, manual

<a id="section-pandas-dataframe-from-records"></a>

## [`pandas.DataFrame.from_records`](../../reference/frame.md#dataframe-from-records)

- [ ] <a id="dataframe-from-records-coerce-float-false"></a>`pandas.DataFrame.from_records(coerce_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-from-records-coerce-float-true"></a>`pandas.DataFrame.from_records(coerce_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-ge"></a>

## [`pandas.DataFrame.ge`](../../reference/frame.md#dataframe-ge)

- [ ] <a id="dataframe-ge-axis-columns"></a>`pandas.DataFrame.ge(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-ge-axis-index"></a>`pandas.DataFrame.ge(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-ge-axis-rows"></a>`pandas.DataFrame.ge(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-ge-axis-0"></a>`pandas.DataFrame.ge(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-ge-axis-1"></a>`pandas.DataFrame.ge(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-groupby"></a>

## [`pandas.DataFrame.groupby`](../../reference/frame.md#dataframe-groupby)

- [ ] <a id="dataframe-groupby-as-index-false"></a>`pandas.DataFrame.groupby(as_index=False)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="dataframe-groupby-as-index-true"></a>`pandas.DataFrame.groupby(as_index=True)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="dataframe-groupby-dropna-false"></a>`pandas.DataFrame.groupby(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="dataframe-groupby-dropna-true"></a>`pandas.DataFrame.groupby(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="dataframe-groupby-group-keys-false"></a>`pandas.DataFrame.groupby(group_keys=False)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="dataframe-groupby-group-keys-true"></a>`pandas.DataFrame.groupby(group_keys=True)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="dataframe-groupby-observed-false"></a>`pandas.DataFrame.groupby(observed=False)` Include unused categories and missing keys. Check which combinations occur, in what order and with which reduction identity. annotation, boolean default, manual
- [ ] <a id="dataframe-groupby-observed-true"></a>`pandas.DataFrame.groupby(observed=True)` Include unused categories and missing keys. Check which combinations occur, in what order and with which reduction identity. annotation, boolean default, manual
- [ ] <a id="dataframe-groupby-sort-false"></a>`pandas.DataFrame.groupby(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="dataframe-groupby-sort-true"></a>`pandas.DataFrame.groupby(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-dataframe-gt"></a>

## [`pandas.DataFrame.gt`](../../reference/frame.md#dataframe-gt)

- [ ] <a id="dataframe-gt-axis-columns"></a>`pandas.DataFrame.gt(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-gt-axis-index"></a>`pandas.DataFrame.gt(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-gt-axis-rows"></a>`pandas.DataFrame.gt(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-gt-axis-0"></a>`pandas.DataFrame.gt(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-gt-axis-1"></a>`pandas.DataFrame.gt(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-hist"></a>

## [`pandas.DataFrame.hist`](../../reference/frame.md#dataframe-hist)

- [ ] <a id="dataframe-hist-grid-false"></a>`pandas.DataFrame.hist(grid=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-hist-grid-true"></a>`pandas.DataFrame.hist(grid=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-hist-legend-false"></a>`pandas.DataFrame.hist(legend=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-hist-legend-true"></a>`pandas.DataFrame.hist(legend=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-hist-sharex-false"></a>`pandas.DataFrame.hist(sharex=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-hist-sharex-true"></a>`pandas.DataFrame.hist(sharex=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-hist-sharey-false"></a>`pandas.DataFrame.hist(sharey=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-hist-sharey-true"></a>`pandas.DataFrame.hist(sharey=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-idxmax"></a>

## [`pandas.DataFrame.idxmax`](../../reference/frame.md#dataframe-idxmax)

- [ ] <a id="dataframe-idxmax-axis-columns"></a>`pandas.DataFrame.idxmax(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-idxmax-axis-index"></a>`pandas.DataFrame.idxmax(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-idxmax-axis-rows"></a>`pandas.DataFrame.idxmax(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-idxmax-axis-0"></a>`pandas.DataFrame.idxmax(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-idxmax-axis-1"></a>`pandas.DataFrame.idxmax(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-idxmax-numeric-only-false"></a>`pandas.DataFrame.idxmax(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-idxmax-numeric-only-true"></a>`pandas.DataFrame.idxmax(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-idxmax-skipna-false"></a>`pandas.DataFrame.idxmax(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="dataframe-idxmax-skipna-true"></a>`pandas.DataFrame.idxmax(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-dataframe-idxmin"></a>

## [`pandas.DataFrame.idxmin`](../../reference/frame.md#dataframe-idxmin)

- [ ] <a id="dataframe-idxmin-axis-columns"></a>`pandas.DataFrame.idxmin(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-idxmin-axis-index"></a>`pandas.DataFrame.idxmin(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-idxmin-axis-rows"></a>`pandas.DataFrame.idxmin(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-idxmin-axis-0"></a>`pandas.DataFrame.idxmin(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-idxmin-axis-1"></a>`pandas.DataFrame.idxmin(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-idxmin-numeric-only-false"></a>`pandas.DataFrame.idxmin(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-idxmin-numeric-only-true"></a>`pandas.DataFrame.idxmin(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-idxmin-skipna-false"></a>`pandas.DataFrame.idxmin(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="dataframe-idxmin-skipna-true"></a>`pandas.DataFrame.idxmin(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-dataframe-infer-objects"></a>

## [`pandas.DataFrame.infer_objects`](../../reference/frame.md#dataframe-infer-objects)

- [ ] <a id="dataframe-infer-objects-copy-false"></a>`pandas.DataFrame.infer_objects(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-infer-objects-copy-true"></a>`pandas.DataFrame.infer_objects(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-dataframe-info"></a>

## [`pandas.DataFrame.info`](../../reference/frame.md#dataframe-info)

- [ ] <a id="dataframe-info-memory-usage-false"></a>`pandas.DataFrame.info(memory_usage=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-info-memory-usage-none"></a>`pandas.DataFrame.info(memory_usage=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-info-memory-usage-true"></a>`pandas.DataFrame.info(memory_usage=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-info-show-counts-false"></a>`pandas.DataFrame.info(show_counts=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-info-show-counts-none"></a>`pandas.DataFrame.info(show_counts=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-info-show-counts-true"></a>`pandas.DataFrame.info(show_counts=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-info-verbose-false"></a>`pandas.DataFrame.info(verbose=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-info-verbose-none"></a>`pandas.DataFrame.info(verbose=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-info-verbose-true"></a>`pandas.DataFrame.info(verbose=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual

<a id="section-pandas-dataframe-insert"></a>

## [`pandas.DataFrame.insert`](../../reference/frame.md#dataframe-insert)

- [ ] <a id="dataframe-insert-allow-duplicates-false"></a>`pandas.DataFrame.insert(allow_duplicates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-insert-allow-duplicates-true"></a>`pandas.DataFrame.insert(allow_duplicates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-interpolate"></a>

## [`pandas.DataFrame.interpolate`](../../reference/frame.md#dataframe-interpolate)

- [ ] <a id="dataframe-interpolate-axis-columns"></a>`pandas.DataFrame.interpolate(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-interpolate-axis-index"></a>`pandas.DataFrame.interpolate(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-interpolate-axis-rows"></a>`pandas.DataFrame.interpolate(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-interpolate-axis-0"></a>`pandas.DataFrame.interpolate(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-interpolate-axis-1"></a>`pandas.DataFrame.interpolate(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-interpolate-axis-none"></a>`pandas.DataFrame.interpolate(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-interpolate-inplace-false"></a>`pandas.DataFrame.interpolate(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="dataframe-interpolate-inplace-true"></a>`pandas.DataFrame.interpolate(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="dataframe-interpolate-limit-area-inside"></a>`pandas.DataFrame.interpolate(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual, manual list
- [ ] <a id="dataframe-interpolate-limit-area-outside"></a>`pandas.DataFrame.interpolate(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual, manual list
- [ ] <a id="dataframe-interpolate-limit-area-none"></a>`pandas.DataFrame.interpolate(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual
- [ ] <a id="dataframe-interpolate-limit-direction-backward"></a>`pandas.DataFrame.interpolate(limit_direction='backward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual
- [ ] <a id="dataframe-interpolate-limit-direction-both"></a>`pandas.DataFrame.interpolate(limit_direction='both')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual
- [ ] <a id="dataframe-interpolate-limit-direction-forward"></a>`pandas.DataFrame.interpolate(limit_direction='forward')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation, manual
- [ ] <a id="dataframe-interpolate-limit-direction-none"></a>`pandas.DataFrame.interpolate(limit_direction=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="dataframe-interpolate-method-akima"></a>`pandas.DataFrame.interpolate(method='akima')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="dataframe-interpolate-method-barycentric"></a>`pandas.DataFrame.interpolate(method='barycentric')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="dataframe-interpolate-method-cubic"></a>`pandas.DataFrame.interpolate(method='cubic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="dataframe-interpolate-method-cubicspline"></a>`pandas.DataFrame.interpolate(method='cubicspline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="dataframe-interpolate-method-from-derivatives"></a>`pandas.DataFrame.interpolate(method='from_derivatives')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list
- [ ] <a id="dataframe-interpolate-method-index"></a>`pandas.DataFrame.interpolate(method='index')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list
- [ ] <a id="dataframe-interpolate-method-krogh"></a>`pandas.DataFrame.interpolate(method='krogh')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list
- [ ] <a id="dataframe-interpolate-method-linear"></a>`pandas.DataFrame.interpolate(method='linear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list
- [ ] <a id="dataframe-interpolate-method-nearest"></a>`pandas.DataFrame.interpolate(method='nearest')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list
- [ ] <a id="dataframe-interpolate-method-pchip"></a>`pandas.DataFrame.interpolate(method='pchip')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="dataframe-interpolate-method-piecewise-polynomial"></a>`pandas.DataFrame.interpolate(method='piecewise_polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="dataframe-interpolate-method-polynomial"></a>`pandas.DataFrame.interpolate(method='polynomial')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="dataframe-interpolate-method-quadratic"></a>`pandas.DataFrame.interpolate(method='quadratic')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="dataframe-interpolate-method-slinear"></a>`pandas.DataFrame.interpolate(method='slinear')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="dataframe-interpolate-method-spline"></a>`pandas.DataFrame.interpolate(method='spline')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation
- [ ] <a id="dataframe-interpolate-method-time"></a>`pandas.DataFrame.interpolate(method='time')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list
- [ ] <a id="dataframe-interpolate-method-values"></a>`pandas.DataFrame.interpolate(method='values')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation, manual list
- [ ] <a id="dataframe-interpolate-method-zero"></a>`pandas.DataFrame.interpolate(method='zero')` Compute weights from the actual coordinates. Vary gaps, boundaries, time resolution and missing-value limits. annotation

<a id="section-pandas-dataframe-itertuples"></a>

## [`pandas.DataFrame.itertuples`](../../reference/frame.md#dataframe-itertuples)

- [ ] <a id="dataframe-itertuples-index-false"></a>`pandas.DataFrame.itertuples(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="dataframe-itertuples-index-true"></a>`pandas.DataFrame.itertuples(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual

<a id="section-pandas-dataframe-join"></a>

## [`pandas.DataFrame.join`](../../reference/frame.md#dataframe-join)

- [ ] <a id="dataframe-join-how-cross"></a>`pandas.DataFrame.join(how='cross')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-join-how-inner"></a>`pandas.DataFrame.join(how='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-join-how-left"></a>`pandas.DataFrame.join(how='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-join-how-left-anti"></a>`pandas.DataFrame.join(how='left_anti')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-join-how-outer"></a>`pandas.DataFrame.join(how='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-join-how-right"></a>`pandas.DataFrame.join(how='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-join-how-right-anti"></a>`pandas.DataFrame.join(how='right_anti')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-join-sort-false"></a>`pandas.DataFrame.join(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="dataframe-join-sort-true"></a>`pandas.DataFrame.join(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="dataframe-join-validate-1-1"></a>`pandas.DataFrame.join(validate='1:1')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-join-validate-1-m"></a>`pandas.DataFrame.join(validate='1:m')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-join-validate-m-1"></a>`pandas.DataFrame.join(validate='m:1')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-join-validate-m-m"></a>`pandas.DataFrame.join(validate='m:m')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-join-validate-many-to-many"></a>`pandas.DataFrame.join(validate='many_to_many')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-join-validate-many-to-one"></a>`pandas.DataFrame.join(validate='many_to_one')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-join-validate-one-to-many"></a>`pandas.DataFrame.join(validate='one_to_many')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-join-validate-one-to-one"></a>`pandas.DataFrame.join(validate='one_to_one')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-join-validate-none"></a>`pandas.DataFrame.join(validate=None)` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation

<a id="section-pandas-dataframe-kurt"></a>

## [`pandas.DataFrame.kurt`](../../reference/frame.md#dataframe-kurt)

- [ ] <a id="dataframe-kurt-axis-columns"></a>`pandas.DataFrame.kurt(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-kurt-axis-index"></a>`pandas.DataFrame.kurt(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-kurt-axis-rows"></a>`pandas.DataFrame.kurt(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-kurt-axis-0"></a>`pandas.DataFrame.kurt(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-kurt-axis-1"></a>`pandas.DataFrame.kurt(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-kurt-numeric-only-false"></a>`pandas.DataFrame.kurt(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-kurt-numeric-only-true"></a>`pandas.DataFrame.kurt(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-kurt-skipna-false"></a>`pandas.DataFrame.kurt(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-kurt-skipna-true"></a>`pandas.DataFrame.kurt(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual

<a id="section-pandas-dataframe-kurtosis"></a>

## [`pandas.DataFrame.kurtosis`](../../reference/frame.md#dataframe-kurtosis)

- [ ] <a id="dataframe-kurtosis-axis-columns"></a>`pandas.DataFrame.kurtosis(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-kurtosis-axis-index"></a>`pandas.DataFrame.kurtosis(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-kurtosis-axis-rows"></a>`pandas.DataFrame.kurtosis(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-kurtosis-axis-0"></a>`pandas.DataFrame.kurtosis(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-kurtosis-axis-1"></a>`pandas.DataFrame.kurtosis(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-kurtosis-numeric-only-false"></a>`pandas.DataFrame.kurtosis(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-kurtosis-numeric-only-true"></a>`pandas.DataFrame.kurtosis(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-kurtosis-skipna-false"></a>`pandas.DataFrame.kurtosis(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="dataframe-kurtosis-skipna-true"></a>`pandas.DataFrame.kurtosis(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-dataframe-le"></a>

## [`pandas.DataFrame.le`](../../reference/frame.md#dataframe-le)

- [ ] <a id="dataframe-le-axis-columns"></a>`pandas.DataFrame.le(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-le-axis-index"></a>`pandas.DataFrame.le(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-le-axis-rows"></a>`pandas.DataFrame.le(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-le-axis-0"></a>`pandas.DataFrame.le(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-le-axis-1"></a>`pandas.DataFrame.le(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-lt"></a>

## [`pandas.DataFrame.lt`](../../reference/frame.md#dataframe-lt)

- [ ] <a id="dataframe-lt-axis-columns"></a>`pandas.DataFrame.lt(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-lt-axis-index"></a>`pandas.DataFrame.lt(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-lt-axis-rows"></a>`pandas.DataFrame.lt(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-lt-axis-0"></a>`pandas.DataFrame.lt(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-lt-axis-1"></a>`pandas.DataFrame.lt(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-map"></a>

## [`pandas.DataFrame.map`](../../reference/frame.md#dataframe-map)

- [ ] <a id="dataframe-map-na-action-ignore"></a>`pandas.DataFrame.map(na_action='ignore')` Record callback inputs, positions of skipped entries and the output missing representation. annotation, manual
- [ ] <a id="dataframe-map-na-action-none"></a>`pandas.DataFrame.map(na_action=None)` Record callback inputs, positions of skipped entries and the output missing representation. annotation, manual

<a id="section-pandas-dataframe-mask"></a>

## [`pandas.DataFrame.mask`](../../reference/frame.md#dataframe-mask)

- [ ] <a id="dataframe-mask-axis-columns"></a>`pandas.DataFrame.mask(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-mask-axis-index"></a>`pandas.DataFrame.mask(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-mask-axis-rows"></a>`pandas.DataFrame.mask(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-mask-axis-none"></a>`pandas.DataFrame.mask(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-mask-cond-false"></a>`pandas.DataFrame.mask(cond=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="dataframe-mask-cond-true"></a>`pandas.DataFrame.mask(cond=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="dataframe-mask-inplace-false"></a>`pandas.DataFrame.mask(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="dataframe-mask-inplace-true"></a>`pandas.DataFrame.mask(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual

<a id="section-pandas-dataframe-max"></a>

## [`pandas.DataFrame.max`](../../reference/frame.md#dataframe-max)

- [ ] <a id="dataframe-max-axis-columns"></a>`pandas.DataFrame.max(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-max-axis-index"></a>`pandas.DataFrame.max(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-max-axis-rows"></a>`pandas.DataFrame.max(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-max-axis-0"></a>`pandas.DataFrame.max(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-max-axis-1"></a>`pandas.DataFrame.max(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-max-numeric-only-false"></a>`pandas.DataFrame.max(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-max-numeric-only-true"></a>`pandas.DataFrame.max(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-max-skipna-false"></a>`pandas.DataFrame.max(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-max-skipna-true"></a>`pandas.DataFrame.max(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual

<a id="section-pandas-dataframe-mean"></a>

## [`pandas.DataFrame.mean`](../../reference/frame.md#dataframe-mean)

- [ ] <a id="dataframe-mean-axis-columns"></a>`pandas.DataFrame.mean(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-mean-axis-index"></a>`pandas.DataFrame.mean(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-mean-axis-rows"></a>`pandas.DataFrame.mean(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-mean-axis-0"></a>`pandas.DataFrame.mean(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-mean-axis-1"></a>`pandas.DataFrame.mean(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-mean-numeric-only-false"></a>`pandas.DataFrame.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-mean-numeric-only-true"></a>`pandas.DataFrame.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-mean-skipna-false"></a>`pandas.DataFrame.mean(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-mean-skipna-true"></a>`pandas.DataFrame.mean(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual

<a id="section-pandas-dataframe-median"></a>

## [`pandas.DataFrame.median`](../../reference/frame.md#dataframe-median)

- [ ] <a id="dataframe-median-axis-columns"></a>`pandas.DataFrame.median(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-median-axis-index"></a>`pandas.DataFrame.median(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-median-axis-rows"></a>`pandas.DataFrame.median(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-median-axis-0"></a>`pandas.DataFrame.median(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-median-axis-1"></a>`pandas.DataFrame.median(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-median-numeric-only-false"></a>`pandas.DataFrame.median(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-median-numeric-only-true"></a>`pandas.DataFrame.median(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-median-skipna-false"></a>`pandas.DataFrame.median(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-median-skipna-true"></a>`pandas.DataFrame.median(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual

<a id="section-pandas-dataframe-melt"></a>

## [`pandas.DataFrame.melt`](../../reference/frame.md#dataframe-melt)

- [ ] <a id="dataframe-melt-ignore-index-false"></a>`pandas.DataFrame.melt(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, manual
- [ ] <a id="dataframe-melt-ignore-index-true"></a>`pandas.DataFrame.melt(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, manual

<a id="section-pandas-dataframe-memory-usage"></a>

## [`pandas.DataFrame.memory_usage`](../../reference/frame.md#dataframe-memory-usage)

- [ ] <a id="dataframe-memory-usage-deep-false"></a>`pandas.DataFrame.memory_usage(deep=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="dataframe-memory-usage-deep-true"></a>`pandas.DataFrame.memory_usage(deep=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="dataframe-memory-usage-index-false"></a>`pandas.DataFrame.memory_usage(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="dataframe-memory-usage-index-true"></a>`pandas.DataFrame.memory_usage(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual

<a id="section-pandas-dataframe-merge"></a>

## [`pandas.DataFrame.merge`](../../reference/frame.md#dataframe-merge)

- [ ] <a id="dataframe-merge-copy-false"></a>`pandas.DataFrame.merge(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-merge-copy-true"></a>`pandas.DataFrame.merge(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-merge-how-cross"></a>`pandas.DataFrame.merge(how='cross')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-merge-how-inner"></a>`pandas.DataFrame.merge(how='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-merge-how-left"></a>`pandas.DataFrame.merge(how='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-merge-how-left-anti"></a>`pandas.DataFrame.merge(how='left_anti')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-merge-how-outer"></a>`pandas.DataFrame.merge(how='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-merge-how-right"></a>`pandas.DataFrame.merge(how='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-merge-how-right-anti"></a>`pandas.DataFrame.merge(how='right_anti')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-merge-indicator-false"></a>`pandas.DataFrame.merge(indicator=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-merge-indicator-true"></a>`pandas.DataFrame.merge(indicator=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-merge-left-index-false"></a>`pandas.DataFrame.merge(left_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-merge-left-index-true"></a>`pandas.DataFrame.merge(left_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-merge-right-index-false"></a>`pandas.DataFrame.merge(right_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-merge-right-index-true"></a>`pandas.DataFrame.merge(right_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-merge-sort-false"></a>`pandas.DataFrame.merge(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="dataframe-merge-sort-true"></a>`pandas.DataFrame.merge(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="dataframe-merge-validate-1-1"></a>`pandas.DataFrame.merge(validate='1:1')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-merge-validate-1-m"></a>`pandas.DataFrame.merge(validate='1:m')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-merge-validate-m-1"></a>`pandas.DataFrame.merge(validate='m:1')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-merge-validate-m-m"></a>`pandas.DataFrame.merge(validate='m:m')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-merge-validate-many-to-many"></a>`pandas.DataFrame.merge(validate='many_to_many')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-merge-validate-many-to-one"></a>`pandas.DataFrame.merge(validate='many_to_one')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-merge-validate-one-to-many"></a>`pandas.DataFrame.merge(validate='one_to_many')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-merge-validate-one-to-one"></a>`pandas.DataFrame.merge(validate='one_to_one')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation, manual list
- [ ] <a id="dataframe-merge-validate-none"></a>`pandas.DataFrame.merge(validate=None)` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation

<a id="section-pandas-dataframe-min"></a>

## [`pandas.DataFrame.min`](../../reference/frame.md#dataframe-min)

- [ ] <a id="dataframe-min-axis-columns"></a>`pandas.DataFrame.min(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-min-axis-index"></a>`pandas.DataFrame.min(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-min-axis-rows"></a>`pandas.DataFrame.min(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-min-axis-0"></a>`pandas.DataFrame.min(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-min-axis-1"></a>`pandas.DataFrame.min(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-min-numeric-only-false"></a>`pandas.DataFrame.min(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-min-numeric-only-true"></a>`pandas.DataFrame.min(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-min-skipna-false"></a>`pandas.DataFrame.min(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-min-skipna-true"></a>`pandas.DataFrame.min(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual

<a id="section-pandas-dataframe-mod"></a>

## [`pandas.DataFrame.mod`](../../reference/frame.md#dataframe-mod)

- [ ] <a id="dataframe-mod-axis-columns"></a>`pandas.DataFrame.mod(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-mod-axis-index"></a>`pandas.DataFrame.mod(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-mod-axis-rows"></a>`pandas.DataFrame.mod(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-mod-axis-0"></a>`pandas.DataFrame.mod(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-mod-axis-1"></a>`pandas.DataFrame.mod(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-mode"></a>

## [`pandas.DataFrame.mode`](../../reference/frame.md#dataframe-mode)

- [ ] <a id="dataframe-mode-axis-columns"></a>`pandas.DataFrame.mode(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-mode-axis-index"></a>`pandas.DataFrame.mode(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-mode-axis-rows"></a>`pandas.DataFrame.mode(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-mode-axis-0"></a>`pandas.DataFrame.mode(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-mode-axis-1"></a>`pandas.DataFrame.mode(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-mode-dropna-false"></a>`pandas.DataFrame.mode(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="dataframe-mode-dropna-true"></a>`pandas.DataFrame.mode(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="dataframe-mode-numeric-only-false"></a>`pandas.DataFrame.mode(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-mode-numeric-only-true"></a>`pandas.DataFrame.mode(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-dataframe-mul"></a>

## [`pandas.DataFrame.mul`](../../reference/frame.md#dataframe-mul)

- [ ] <a id="dataframe-mul-axis-columns"></a>`pandas.DataFrame.mul(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-mul-axis-index"></a>`pandas.DataFrame.mul(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-mul-axis-rows"></a>`pandas.DataFrame.mul(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-mul-axis-0"></a>`pandas.DataFrame.mul(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-mul-axis-1"></a>`pandas.DataFrame.mul(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-ne"></a>

## [`pandas.DataFrame.ne`](../../reference/frame.md#dataframe-ne)

- [ ] <a id="dataframe-ne-axis-columns"></a>`pandas.DataFrame.ne(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-ne-axis-index"></a>`pandas.DataFrame.ne(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-ne-axis-rows"></a>`pandas.DataFrame.ne(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-ne-axis-0"></a>`pandas.DataFrame.ne(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-ne-axis-1"></a>`pandas.DataFrame.ne(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-nlargest"></a>

## [`pandas.DataFrame.nlargest`](../../reference/frame.md#dataframe-nlargest)

- [ ] <a id="dataframe-nlargest-keep-all"></a>`pandas.DataFrame.nlargest(keep='all')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="dataframe-nlargest-keep-first"></a>`pandas.DataFrame.nlargest(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="dataframe-nlargest-keep-last"></a>`pandas.DataFrame.nlargest(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual

<a id="section-pandas-dataframe-nsmallest"></a>

## [`pandas.DataFrame.nsmallest`](../../reference/frame.md#dataframe-nsmallest)

- [ ] <a id="dataframe-nsmallest-keep-all"></a>`pandas.DataFrame.nsmallest(keep='all')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="dataframe-nsmallest-keep-first"></a>`pandas.DataFrame.nsmallest(keep='first')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual
- [ ] <a id="dataframe-nsmallest-keep-last"></a>`pandas.DataFrame.nsmallest(keep='last')` Track each occurrence of a duplicate or tie, including the first and last position and missing labels. annotation, manual

<a id="section-pandas-dataframe-nunique"></a>

## [`pandas.DataFrame.nunique`](../../reference/frame.md#dataframe-nunique)

- [ ] <a id="dataframe-nunique-axis-columns"></a>`pandas.DataFrame.nunique(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-nunique-axis-index"></a>`pandas.DataFrame.nunique(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-nunique-axis-rows"></a>`pandas.DataFrame.nunique(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-nunique-axis-0"></a>`pandas.DataFrame.nunique(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-nunique-axis-1"></a>`pandas.DataFrame.nunique(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-nunique-dropna-false"></a>`pandas.DataFrame.nunique(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="dataframe-nunique-dropna-true"></a>`pandas.DataFrame.nunique(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual

<a id="section-pandas-dataframe-pivot-table"></a>

## [`pandas.DataFrame.pivot_table`](../../reference/frame.md#dataframe-pivot-table)

- [ ] <a id="dataframe-pivot-table-dropna-false"></a>`pandas.DataFrame.pivot_table(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="dataframe-pivot-table-dropna-true"></a>`pandas.DataFrame.pivot_table(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="dataframe-pivot-table-margins-false"></a>`pandas.DataFrame.pivot_table(margins=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-pivot-table-margins-true"></a>`pandas.DataFrame.pivot_table(margins=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-pivot-table-observed-false"></a>`pandas.DataFrame.pivot_table(observed=False)` Include unused categories and missing keys. Check which combinations occur, in what order and with which reduction identity. annotation, boolean default, manual
- [ ] <a id="dataframe-pivot-table-observed-true"></a>`pandas.DataFrame.pivot_table(observed=True)` Include unused categories and missing keys. Check which combinations occur, in what order and with which reduction identity. annotation, boolean default, manual
- [ ] <a id="dataframe-pivot-table-sort-false"></a>`pandas.DataFrame.pivot_table(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="dataframe-pivot-table-sort-true"></a>`pandas.DataFrame.pivot_table(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-dataframe-plot"></a>

## [`pandas.DataFrame.plot`](../../reference/frame.md#dataframe-plot)

- [ ] <a id="dataframe-plot-colorbar-false"></a>`pandas.DataFrame.plot(colorbar=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-colorbar-true"></a>`pandas.DataFrame.plot(colorbar=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-grid-false"></a>`pandas.DataFrame.plot(grid=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-grid-true"></a>`pandas.DataFrame.plot(grid=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-include-bool-false"></a>`pandas.DataFrame.plot(include_bool=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-include-bool-true"></a>`pandas.DataFrame.plot(include_bool=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-kind-area"></a>`pandas.DataFrame.plot(kind='area')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.DataFrame.plot.area`](../../reference/frame.md#dataframe-plot-area) · plot registry
- [ ] <a id="dataframe-plot-kind-bar"></a>`pandas.DataFrame.plot(kind='bar')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.DataFrame.plot.bar`](../../reference/frame.md#dataframe-plot-bar) · plot registry
- [ ] <a id="dataframe-plot-kind-barh"></a>`pandas.DataFrame.plot(kind='barh')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.DataFrame.plot.barh`](../../reference/frame.md#dataframe-plot-barh) · plot registry
- [ ] <a id="dataframe-plot-kind-box"></a>`pandas.DataFrame.plot(kind='box')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.DataFrame.plot.box`](../../reference/frame.md#dataframe-plot-box) · plot registry
- [ ] <a id="dataframe-plot-kind-density"></a>`pandas.DataFrame.plot(kind='density')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.DataFrame.plot.density`](../../reference/frame.md#dataframe-plot-density) · plot registry
- [ ] <a id="dataframe-plot-kind-hexbin"></a>`pandas.DataFrame.plot(kind='hexbin')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.DataFrame.plot.hexbin`](../../reference/frame.md#dataframe-plot-hexbin) · plot registry
- [ ] <a id="dataframe-plot-kind-hist"></a>`pandas.DataFrame.plot(kind='hist')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.DataFrame.plot.hist`](../../reference/frame.md#dataframe-plot-hist) · plot registry
- [ ] <a id="dataframe-plot-kind-kde"></a>`pandas.DataFrame.plot(kind='kde')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.DataFrame.plot.kde`](../../reference/frame.md#dataframe-plot-kde) · plot registry
- [ ] <a id="dataframe-plot-kind-line"></a>`pandas.DataFrame.plot(kind='line')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.DataFrame.plot.line`](../../reference/frame.md#dataframe-plot-line) · plot registry
- [ ] <a id="dataframe-plot-kind-pie"></a>`pandas.DataFrame.plot(kind='pie')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.DataFrame.plot.pie`](../../reference/frame.md#dataframe-plot-pie) · plot registry
- [ ] <a id="dataframe-plot-kind-scatter"></a>`pandas.DataFrame.plot(kind='scatter')` Check plotted data and axis labels, required coordinates and unsupported Series or DataFrame inputs. [`pandas.DataFrame.plot.scatter`](../../reference/frame.md#dataframe-plot-scatter) · plot registry
- [ ] <a id="dataframe-plot-legend-reverse"></a>`pandas.DataFrame.plot(legend='reverse')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-legend-false"></a>`pandas.DataFrame.plot(legend=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-legend-true"></a>`pandas.DataFrame.plot(legend=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-loglog-sym"></a>`pandas.DataFrame.plot(loglog='sym')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-loglog-false"></a>`pandas.DataFrame.plot(loglog=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-loglog-true"></a>`pandas.DataFrame.plot(loglog=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-logx-sym"></a>`pandas.DataFrame.plot(logx='sym')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-logx-false"></a>`pandas.DataFrame.plot(logx=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-logx-true"></a>`pandas.DataFrame.plot(logx=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-logy-sym"></a>`pandas.DataFrame.plot(logy='sym')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-logy-false"></a>`pandas.DataFrame.plot(logy=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-logy-true"></a>`pandas.DataFrame.plot(logy=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-mark-right-false"></a>`pandas.DataFrame.plot(mark_right=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-mark-right-true"></a>`pandas.DataFrame.plot(mark_right=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-secondary-y-false"></a>`pandas.DataFrame.plot(secondary_y=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-secondary-y-true"></a>`pandas.DataFrame.plot(secondary_y=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-sharex-false"></a>`pandas.DataFrame.plot(sharex=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-sharex-true"></a>`pandas.DataFrame.plot(sharex=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-sharey-false"></a>`pandas.DataFrame.plot(sharey=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-sharey-true"></a>`pandas.DataFrame.plot(sharey=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-stacked-false"></a>`pandas.DataFrame.plot(stacked=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-stacked-true"></a>`pandas.DataFrame.plot(stacked=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-subplots-false"></a>`pandas.DataFrame.plot(subplots=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-subplots-true"></a>`pandas.DataFrame.plot(subplots=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-table-false"></a>`pandas.DataFrame.plot(table=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-table-true"></a>`pandas.DataFrame.plot(table=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-use-index-false"></a>`pandas.DataFrame.plot(use_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default
- [ ] <a id="dataframe-plot-use-index-true"></a>`pandas.DataFrame.plot(use_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, forwarded default

<a id="section-pandas-dataframe-plot-area"></a>

## [`pandas.DataFrame.plot.area`](../../reference/frame.md#dataframe-plot-area)

- [ ] <a id="dataframe-plot-area-stacked-false"></a>`pandas.DataFrame.plot.area(stacked=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-plot-area-stacked-true"></a>`pandas.DataFrame.plot.area(stacked=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-plot-density"></a>

## [`pandas.DataFrame.plot.density`](../../reference/frame.md#dataframe-plot-density)

- [ ] <a id="dataframe-plot-density-bw-method-scott"></a>`pandas.DataFrame.plot.density(bw_method='scott')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-plot-density-bw-method-silverman"></a>`pandas.DataFrame.plot.density(bw_method='silverman')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-plot-density-bw-method-none"></a>`pandas.DataFrame.plot.density(bw_method=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-dataframe-plot-kde"></a>

## [`pandas.DataFrame.plot.kde`](../../reference/frame.md#dataframe-plot-kde)

- [ ] <a id="dataframe-plot-kde-bw-method-scott"></a>`pandas.DataFrame.plot.kde(bw_method='scott')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-plot-kde-bw-method-silverman"></a>`pandas.DataFrame.plot.kde(bw_method='silverman')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-plot-kde-bw-method-none"></a>`pandas.DataFrame.plot.kde(bw_method=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-dataframe-pow"></a>

## [`pandas.DataFrame.pow`](../../reference/frame.md#dataframe-pow)

- [ ] <a id="dataframe-pow-axis-columns"></a>`pandas.DataFrame.pow(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-pow-axis-index"></a>`pandas.DataFrame.pow(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-pow-axis-rows"></a>`pandas.DataFrame.pow(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-pow-axis-0"></a>`pandas.DataFrame.pow(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-pow-axis-1"></a>`pandas.DataFrame.pow(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-prod"></a>

## [`pandas.DataFrame.prod`](../../reference/frame.md#dataframe-prod)

- [ ] <a id="dataframe-prod-axis-columns"></a>`pandas.DataFrame.prod(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-prod-axis-index"></a>`pandas.DataFrame.prod(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-prod-axis-rows"></a>`pandas.DataFrame.prod(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-prod-axis-0"></a>`pandas.DataFrame.prod(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-prod-axis-1"></a>`pandas.DataFrame.prod(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-prod-numeric-only-false"></a>`pandas.DataFrame.prod(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-prod-numeric-only-true"></a>`pandas.DataFrame.prod(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-prod-skipna-false"></a>`pandas.DataFrame.prod(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="dataframe-prod-skipna-true"></a>`pandas.DataFrame.prod(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-dataframe-product"></a>

## [`pandas.DataFrame.product`](../../reference/frame.md#dataframe-product)

- [ ] <a id="dataframe-product-axis-columns"></a>`pandas.DataFrame.product(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-product-axis-index"></a>`pandas.DataFrame.product(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-product-axis-rows"></a>`pandas.DataFrame.product(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-product-axis-0"></a>`pandas.DataFrame.product(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-product-axis-1"></a>`pandas.DataFrame.product(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-product-numeric-only-false"></a>`pandas.DataFrame.product(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-product-numeric-only-true"></a>`pandas.DataFrame.product(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-product-skipna-false"></a>`pandas.DataFrame.product(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="dataframe-product-skipna-true"></a>`pandas.DataFrame.product(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-dataframe-quantile"></a>

## [`pandas.DataFrame.quantile`](../../reference/frame.md#dataframe-quantile)

- [ ] <a id="dataframe-quantile-axis-columns"></a>`pandas.DataFrame.quantile(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-quantile-axis-index"></a>`pandas.DataFrame.quantile(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-quantile-axis-rows"></a>`pandas.DataFrame.quantile(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-quantile-axis-0"></a>`pandas.DataFrame.quantile(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-quantile-axis-1"></a>`pandas.DataFrame.quantile(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-quantile-interpolation-higher"></a>`pandas.DataFrame.quantile(interpolation='higher')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, declaration, manual
- [ ] <a id="dataframe-quantile-interpolation-linear"></a>`pandas.DataFrame.quantile(interpolation='linear')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, declaration, manual
- [ ] <a id="dataframe-quantile-interpolation-lower"></a>`pandas.DataFrame.quantile(interpolation='lower')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, declaration, manual
- [ ] <a id="dataframe-quantile-interpolation-midpoint"></a>`pandas.DataFrame.quantile(interpolation='midpoint')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, declaration, manual
- [ ] <a id="dataframe-quantile-interpolation-nearest"></a>`pandas.DataFrame.quantile(interpolation='nearest')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, declaration, manual
- [ ] <a id="dataframe-quantile-method-single"></a>`pandas.DataFrame.quantile(method='single')` Compare sorted order statistics and interpolation weights. Check endpoints, repetition and a vector of probabilities. annotation, declaration, manual
- [ ] <a id="dataframe-quantile-method-table"></a>`pandas.DataFrame.quantile(method='table')` Compare sorted order statistics and interpolation weights. Check endpoints, repetition and a vector of probabilities. annotation, declaration, manual
- [ ] <a id="dataframe-quantile-numeric-only-false"></a>`pandas.DataFrame.quantile(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-quantile-numeric-only-true"></a>`pandas.DataFrame.quantile(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual

<a id="section-pandas-dataframe-query"></a>

## [`pandas.DataFrame.query`](../../reference/frame.md#dataframe-query)

- [ ] <a id="dataframe-query-engine-numexpr"></a>`pandas.DataFrame.query(engine='numexpr')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration, expression registry, manual, manual list
- [ ] <a id="dataframe-query-engine-python"></a>`pandas.DataFrame.query(engine='python')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration, expression registry, manual, manual list
- [ ] <a id="dataframe-query-engine-none"></a>`pandas.DataFrame.query(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, engine selection
- [ ] <a id="dataframe-query-inplace-false"></a>`pandas.DataFrame.query(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-query-inplace-true"></a>`pandas.DataFrame.query(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-query-parser-pandas"></a>`pandas.DataFrame.query(parser='pandas')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, expression registry, manual
- [ ] <a id="dataframe-query-parser-python"></a>`pandas.DataFrame.query(parser='python')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, expression registry, manual

<a id="section-pandas-dataframe-radd"></a>

## [`pandas.DataFrame.radd`](../../reference/frame.md#dataframe-radd)

- [ ] <a id="dataframe-radd-axis-columns"></a>`pandas.DataFrame.radd(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-radd-axis-index"></a>`pandas.DataFrame.radd(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-radd-axis-rows"></a>`pandas.DataFrame.radd(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-radd-axis-0"></a>`pandas.DataFrame.radd(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-radd-axis-1"></a>`pandas.DataFrame.radd(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-rank"></a>

## [`pandas.DataFrame.rank`](../../reference/frame.md#dataframe-rank)

- [ ] <a id="dataframe-rank-ascending-false"></a>`pandas.DataFrame.rank(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="dataframe-rank-ascending-true"></a>`pandas.DataFrame.rank(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="dataframe-rank-axis-columns"></a>`pandas.DataFrame.rank(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rank-axis-index"></a>`pandas.DataFrame.rank(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rank-axis-rows"></a>`pandas.DataFrame.rank(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-rank-axis-0"></a>`pandas.DataFrame.rank(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-rank-axis-1"></a>`pandas.DataFrame.rank(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-rank-method-average"></a>`pandas.DataFrame.rank(method='average')` Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="dataframe-rank-method-dense"></a>`pandas.DataFrame.rank(method='dense')` Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="dataframe-rank-method-first"></a>`pandas.DataFrame.rank(method='first')` Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="dataframe-rank-method-max"></a>`pandas.DataFrame.rank(method='max')` Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="dataframe-rank-method-min"></a>`pandas.DataFrame.rank(method='min')` Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="dataframe-rank-na-option-bottom"></a>`pandas.DataFrame.rank(na_option='bottom')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-rank-na-option-keep"></a>`pandas.DataFrame.rank(na_option='keep')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-rank-na-option-top"></a>`pandas.DataFrame.rank(na_option='top')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-rank-numeric-only-false"></a>`pandas.DataFrame.rank(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-rank-numeric-only-true"></a>`pandas.DataFrame.rank(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-rank-pct-false"></a>`pandas.DataFrame.rank(pct=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-rank-pct-true"></a>`pandas.DataFrame.rank(pct=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-rdiv"></a>

## [`pandas.DataFrame.rdiv`](../../reference/frame.md#dataframe-rdiv)

- [ ] <a id="dataframe-rdiv-axis-columns"></a>`pandas.DataFrame.rdiv(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rdiv-axis-index"></a>`pandas.DataFrame.rdiv(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rdiv-axis-rows"></a>`pandas.DataFrame.rdiv(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-rdiv-axis-0"></a>`pandas.DataFrame.rdiv(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-rdiv-axis-1"></a>`pandas.DataFrame.rdiv(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-reindex"></a>

## [`pandas.DataFrame.reindex`](../../reference/frame.md#dataframe-reindex)

- [ ] <a id="dataframe-reindex-axis-columns"></a>`pandas.DataFrame.reindex(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-reindex-axis-index"></a>`pandas.DataFrame.reindex(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-reindex-axis-rows"></a>`pandas.DataFrame.reindex(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-reindex-axis-none"></a>`pandas.DataFrame.reindex(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-reindex-copy-false"></a>`pandas.DataFrame.reindex(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-reindex-copy-true"></a>`pandas.DataFrame.reindex(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-reindex-fill-value-false"></a>`pandas.DataFrame.reindex(fill_value=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-reindex-fill-value-true"></a>`pandas.DataFrame.reindex(fill_value=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-reindex-method-backfill"></a>`pandas.DataFrame.reindex(method='backfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="dataframe-reindex-method-bfill"></a>`pandas.DataFrame.reindex(method='bfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="dataframe-reindex-method-ffill"></a>`pandas.DataFrame.reindex(method='ffill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="dataframe-reindex-method-nearest"></a>`pandas.DataFrame.reindex(method='nearest')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="dataframe-reindex-method-pad"></a>`pandas.DataFrame.reindex(method='pad')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="dataframe-reindex-method-none"></a>`pandas.DataFrame.reindex(method=None)` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual

<a id="section-pandas-dataframe-reindex-like"></a>

## [`pandas.DataFrame.reindex_like`](../../reference/frame.md#dataframe-reindex-like)

- [ ] <a id="dataframe-reindex-like-copy-false"></a>`pandas.DataFrame.reindex_like(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-reindex-like-copy-true"></a>`pandas.DataFrame.reindex_like(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-reindex-like-method-backfill"></a>`pandas.DataFrame.reindex_like(method='backfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="dataframe-reindex-like-method-bfill"></a>`pandas.DataFrame.reindex_like(method='bfill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="dataframe-reindex-like-method-ffill"></a>`pandas.DataFrame.reindex_like(method='ffill')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="dataframe-reindex-like-method-nearest"></a>`pandas.DataFrame.reindex_like(method='nearest')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="dataframe-reindex-like-method-pad"></a>`pandas.DataFrame.reindex_like(method='pad')` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual
- [ ] <a id="dataframe-reindex-like-method-none"></a>`pandas.DataFrame.reindex_like(method=None)` Trace source positions for each requested label. Check duplicate targets, filled gaps, tolerance and both axes. annotation, manual

<a id="section-pandas-dataframe-rename"></a>

## [`pandas.DataFrame.rename`](../../reference/frame.md#dataframe-rename)

- [ ] <a id="dataframe-rename-axis-columns"></a>`pandas.DataFrame.rename(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-rename-axis-index"></a>`pandas.DataFrame.rename(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-rename-axis-rows"></a>`pandas.DataFrame.rename(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-rename-axis-0"></a>`pandas.DataFrame.rename(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-rename-axis-1"></a>`pandas.DataFrame.rename(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-rename-axis-none"></a>`pandas.DataFrame.rename(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-rename-copy-false"></a>`pandas.DataFrame.rename(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, declaration, manual
- [ ] <a id="dataframe-rename-copy-true"></a>`pandas.DataFrame.rename(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, declaration, manual
- [ ] <a id="dataframe-rename-errors-ignore"></a>`pandas.DataFrame.rename(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration, manual
- [ ] <a id="dataframe-rename-errors-raise"></a>`pandas.DataFrame.rename(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration, manual
- [ ] <a id="dataframe-rename-inplace-false"></a>`pandas.DataFrame.rename(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-rename-inplace-true"></a>`pandas.DataFrame.rename(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual

<a id="section-pandas-dataframe-rename-axis"></a>

## [`pandas.DataFrame.rename_axis`](../../reference/frame.md#dataframe-rename-axis)

- [ ] <a id="dataframe-rename-axis-axis-columns"></a>`pandas.DataFrame.rename_axis(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-rename-axis-axis-index"></a>`pandas.DataFrame.rename_axis(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-rename-axis-axis-rows"></a>`pandas.DataFrame.rename_axis(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-rename-axis-axis-0"></a>`pandas.DataFrame.rename_axis(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-rename-axis-axis-1"></a>`pandas.DataFrame.rename_axis(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-rename-axis-copy-false"></a>`pandas.DataFrame.rename_axis(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, declaration, manual
- [ ] <a id="dataframe-rename-axis-copy-true"></a>`pandas.DataFrame.rename_axis(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, declaration, manual
- [ ] <a id="dataframe-rename-axis-inplace-false"></a>`pandas.DataFrame.rename_axis(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-rename-axis-inplace-true"></a>`pandas.DataFrame.rename_axis(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual

<a id="section-pandas-dataframe-reorder-levels"></a>

## [`pandas.DataFrame.reorder_levels`](../../reference/frame.md#dataframe-reorder-levels)

- [ ] <a id="dataframe-reorder-levels-axis-columns"></a>`pandas.DataFrame.reorder_levels(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-reorder-levels-axis-index"></a>`pandas.DataFrame.reorder_levels(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-reorder-levels-axis-rows"></a>`pandas.DataFrame.reorder_levels(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-reorder-levels-axis-0"></a>`pandas.DataFrame.reorder_levels(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-reorder-levels-axis-1"></a>`pandas.DataFrame.reorder_levels(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-replace"></a>

## [`pandas.DataFrame.replace`](../../reference/frame.md#dataframe-replace)

- [ ] <a id="dataframe-replace-inplace-false"></a>`pandas.DataFrame.replace(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="dataframe-replace-inplace-true"></a>`pandas.DataFrame.replace(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="dataframe-replace-regex-false"></a>`pandas.DataFrame.replace(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default, manual
- [ ] <a id="dataframe-replace-regex-true"></a>`pandas.DataFrame.replace(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default, manual

<a id="section-pandas-dataframe-resample"></a>

## [`pandas.DataFrame.resample`](../../reference/frame.md#dataframe-resample)

- [ ] <a id="dataframe-resample-closed-left"></a>`pandas.DataFrame.resample(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="dataframe-resample-closed-right"></a>`pandas.DataFrame.resample(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="dataframe-resample-closed-none"></a>`pandas.DataFrame.resample(closed=None)` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="dataframe-resample-convention-e"></a>`pandas.DataFrame.resample(convention='e')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-resample-convention-end"></a>`pandas.DataFrame.resample(convention='end')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-resample-convention-s"></a>`pandas.DataFrame.resample(convention='s')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-resample-convention-start"></a>`pandas.DataFrame.resample(convention='start')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-resample-group-keys-false"></a>`pandas.DataFrame.resample(group_keys=False)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="dataframe-resample-group-keys-true"></a>`pandas.DataFrame.resample(group_keys=True)` Compare key placement, index levels, names and row alignment after grouping. annotation, boolean default, manual
- [ ] <a id="dataframe-resample-label-left"></a>`pandas.DataFrame.resample(label='left')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-resample-label-right"></a>`pandas.DataFrame.resample(label='right')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-resample-label-none"></a>`pandas.DataFrame.resample(label=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-resample-origin-end"></a>`pandas.DataFrame.resample(origin='end')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="dataframe-resample-origin-end-day"></a>`pandas.DataFrame.resample(origin='end_day')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="dataframe-resample-origin-epoch"></a>`pandas.DataFrame.resample(origin='epoch')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="dataframe-resample-origin-start"></a>`pandas.DataFrame.resample(origin='start')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="dataframe-resample-origin-start-day"></a>`pandas.DataFrame.resample(origin='start_day')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list

<a id="section-pandas-dataframe-reset-index"></a>

## [`pandas.DataFrame.reset_index`](../../reference/frame.md#dataframe-reset-index)

- [ ] <a id="dataframe-reset-index-allow-duplicates-false"></a>`pandas.DataFrame.reset_index(allow_duplicates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-reset-index-allow-duplicates-true"></a>`pandas.DataFrame.reset_index(allow_duplicates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-reset-index-drop-false"></a>`pandas.DataFrame.reset_index(drop=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-reset-index-drop-true"></a>`pandas.DataFrame.reset_index(drop=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-reset-index-inplace-false"></a>`pandas.DataFrame.reset_index(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-reset-index-inplace-true"></a>`pandas.DataFrame.reset_index(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual

<a id="section-pandas-dataframe-rfloordiv"></a>

## [`pandas.DataFrame.rfloordiv`](../../reference/frame.md#dataframe-rfloordiv)

- [ ] <a id="dataframe-rfloordiv-axis-columns"></a>`pandas.DataFrame.rfloordiv(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rfloordiv-axis-index"></a>`pandas.DataFrame.rfloordiv(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rfloordiv-axis-rows"></a>`pandas.DataFrame.rfloordiv(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-rfloordiv-axis-0"></a>`pandas.DataFrame.rfloordiv(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-rfloordiv-axis-1"></a>`pandas.DataFrame.rfloordiv(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-rmod"></a>

## [`pandas.DataFrame.rmod`](../../reference/frame.md#dataframe-rmod)

- [ ] <a id="dataframe-rmod-axis-columns"></a>`pandas.DataFrame.rmod(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rmod-axis-index"></a>`pandas.DataFrame.rmod(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rmod-axis-rows"></a>`pandas.DataFrame.rmod(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-rmod-axis-0"></a>`pandas.DataFrame.rmod(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-rmod-axis-1"></a>`pandas.DataFrame.rmod(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-rmul"></a>

## [`pandas.DataFrame.rmul`](../../reference/frame.md#dataframe-rmul)

- [ ] <a id="dataframe-rmul-axis-columns"></a>`pandas.DataFrame.rmul(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rmul-axis-index"></a>`pandas.DataFrame.rmul(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rmul-axis-rows"></a>`pandas.DataFrame.rmul(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-rmul-axis-0"></a>`pandas.DataFrame.rmul(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-rmul-axis-1"></a>`pandas.DataFrame.rmul(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-rolling"></a>

## [`pandas.DataFrame.rolling`](../../reference/frame.md#dataframe-rolling)

- [ ] <a id="dataframe-rolling-center-false"></a>`pandas.DataFrame.rolling(center=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-rolling-center-true"></a>`pandas.DataFrame.rolling(center=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-rolling-closed-both"></a>`pandas.DataFrame.rolling(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="dataframe-rolling-closed-left"></a>`pandas.DataFrame.rolling(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="dataframe-rolling-closed-neither"></a>`pandas.DataFrame.rolling(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="dataframe-rolling-closed-right"></a>`pandas.DataFrame.rolling(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="dataframe-rolling-closed-none"></a>`pandas.DataFrame.rolling(closed=None)` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="dataframe-rolling-method-single"></a>`pandas.DataFrame.rolling(method='single')` Enumerate each window from its bounds. Check closure, centering, step, minimum observations and irregular timestamps. docstring, manual
- [ ] <a id="dataframe-rolling-method-table"></a>`pandas.DataFrame.rolling(method='table')` Enumerate each window from its bounds. Check closure, centering, step, minimum observations and irregular timestamps. docstring, manual

<a id="section-pandas-dataframe-rpow"></a>

## [`pandas.DataFrame.rpow`](../../reference/frame.md#dataframe-rpow)

- [ ] <a id="dataframe-rpow-axis-columns"></a>`pandas.DataFrame.rpow(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rpow-axis-index"></a>`pandas.DataFrame.rpow(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rpow-axis-rows"></a>`pandas.DataFrame.rpow(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-rpow-axis-0"></a>`pandas.DataFrame.rpow(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-rpow-axis-1"></a>`pandas.DataFrame.rpow(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-rsub"></a>

## [`pandas.DataFrame.rsub`](../../reference/frame.md#dataframe-rsub)

- [ ] <a id="dataframe-rsub-axis-columns"></a>`pandas.DataFrame.rsub(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rsub-axis-index"></a>`pandas.DataFrame.rsub(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rsub-axis-rows"></a>`pandas.DataFrame.rsub(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-rsub-axis-0"></a>`pandas.DataFrame.rsub(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-rsub-axis-1"></a>`pandas.DataFrame.rsub(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-rtruediv"></a>

## [`pandas.DataFrame.rtruediv`](../../reference/frame.md#dataframe-rtruediv)

- [ ] <a id="dataframe-rtruediv-axis-columns"></a>`pandas.DataFrame.rtruediv(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rtruediv-axis-index"></a>`pandas.DataFrame.rtruediv(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-rtruediv-axis-rows"></a>`pandas.DataFrame.rtruediv(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-rtruediv-axis-0"></a>`pandas.DataFrame.rtruediv(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-rtruediv-axis-1"></a>`pandas.DataFrame.rtruediv(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-sample"></a>

## [`pandas.DataFrame.sample`](../../reference/frame.md#dataframe-sample)

- [ ] <a id="dataframe-sample-axis-columns"></a>`pandas.DataFrame.sample(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-sample-axis-index"></a>`pandas.DataFrame.sample(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-sample-axis-rows"></a>`pandas.DataFrame.sample(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-sample-axis-0"></a>`pandas.DataFrame.sample(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-sample-axis-1"></a>`pandas.DataFrame.sample(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-sample-axis-none"></a>`pandas.DataFrame.sample(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-sample-ignore-index-false"></a>`pandas.DataFrame.sample(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, manual
- [ ] <a id="dataframe-sample-ignore-index-true"></a>`pandas.DataFrame.sample(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, manual
- [ ] <a id="dataframe-sample-replace-false"></a>`pandas.DataFrame.sample(replace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-sample-replace-true"></a>`pandas.DataFrame.sample(replace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-sem"></a>

## [`pandas.DataFrame.sem`](../../reference/frame.md#dataframe-sem)

- [ ] <a id="dataframe-sem-axis-columns"></a>`pandas.DataFrame.sem(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-sem-axis-index"></a>`pandas.DataFrame.sem(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-sem-axis-rows"></a>`pandas.DataFrame.sem(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-sem-axis-0"></a>`pandas.DataFrame.sem(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-sem-axis-1"></a>`pandas.DataFrame.sem(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-sem-numeric-only-false"></a>`pandas.DataFrame.sem(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-sem-numeric-only-true"></a>`pandas.DataFrame.sem(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-sem-skipna-false"></a>`pandas.DataFrame.sem(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-sem-skipna-true"></a>`pandas.DataFrame.sem(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual

<a id="section-pandas-dataframe-set-axis"></a>

## [`pandas.DataFrame.set_axis`](../../reference/frame.md#dataframe-set-axis)

- [ ] <a id="dataframe-set-axis-axis-columns"></a>`pandas.DataFrame.set_axis(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-set-axis-axis-index"></a>`pandas.DataFrame.set_axis(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-set-axis-axis-rows"></a>`pandas.DataFrame.set_axis(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-set-axis-axis-0"></a>`pandas.DataFrame.set_axis(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-set-axis-axis-1"></a>`pandas.DataFrame.set_axis(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-set-axis-copy-false"></a>`pandas.DataFrame.set_axis(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-set-axis-copy-true"></a>`pandas.DataFrame.set_axis(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-dataframe-set-flags"></a>

## [`pandas.DataFrame.set_flags`](../../reference/frame.md#dataframe-set-flags)

- [ ] <a id="dataframe-set-flags-allows-duplicate-labels-false"></a>`pandas.DataFrame.set_flags(allows_duplicate_labels=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-set-flags-allows-duplicate-labels-none"></a>`pandas.DataFrame.set_flags(allows_duplicate_labels=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-set-flags-allows-duplicate-labels-true"></a>`pandas.DataFrame.set_flags(allows_duplicate_labels=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-set-flags-copy-false"></a>`pandas.DataFrame.set_flags(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-set-flags-copy-true"></a>`pandas.DataFrame.set_flags(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-dataframe-set-index"></a>

## [`pandas.DataFrame.set_index`](../../reference/frame.md#dataframe-set-index)

- [ ] <a id="dataframe-set-index-append-false"></a>`pandas.DataFrame.set_index(append=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-set-index-append-true"></a>`pandas.DataFrame.set_index(append=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-set-index-drop-false"></a>`pandas.DataFrame.set_index(drop=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-set-index-drop-true"></a>`pandas.DataFrame.set_index(drop=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-set-index-inplace-false"></a>`pandas.DataFrame.set_index(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-set-index-inplace-true"></a>`pandas.DataFrame.set_index(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-set-index-verify-integrity-false"></a>`pandas.DataFrame.set_index(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="dataframe-set-index-verify-integrity-true"></a>`pandas.DataFrame.set_index(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual

<a id="section-pandas-dataframe-shift"></a>

## [`pandas.DataFrame.shift`](../../reference/frame.md#dataframe-shift)

- [ ] <a id="dataframe-shift-axis-columns"></a>`pandas.DataFrame.shift(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-shift-axis-index"></a>`pandas.DataFrame.shift(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-shift-axis-rows"></a>`pandas.DataFrame.shift(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-shift-axis-0"></a>`pandas.DataFrame.shift(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-shift-axis-1"></a>`pandas.DataFrame.shift(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-shift-axis-none"></a>`pandas.DataFrame.shift(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-skew"></a>

## [`pandas.DataFrame.skew`](../../reference/frame.md#dataframe-skew)

- [ ] <a id="dataframe-skew-axis-columns"></a>`pandas.DataFrame.skew(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-skew-axis-index"></a>`pandas.DataFrame.skew(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-skew-axis-rows"></a>`pandas.DataFrame.skew(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-skew-axis-0"></a>`pandas.DataFrame.skew(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-skew-axis-1"></a>`pandas.DataFrame.skew(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-skew-numeric-only-false"></a>`pandas.DataFrame.skew(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-skew-numeric-only-true"></a>`pandas.DataFrame.skew(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-skew-skipna-false"></a>`pandas.DataFrame.skew(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-skew-skipna-true"></a>`pandas.DataFrame.skew(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual

<a id="section-pandas-dataframe-sort-index"></a>

## [`pandas.DataFrame.sort_index`](../../reference/frame.md#dataframe-sort-index)

- [ ] <a id="dataframe-sort-index-ascending-false"></a>`pandas.DataFrame.sort_index(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-sort-index-ascending-true"></a>`pandas.DataFrame.sort_index(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-sort-index-axis-columns"></a>`pandas.DataFrame.sort_index(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-sort-index-axis-index"></a>`pandas.DataFrame.sort_index(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-sort-index-axis-rows"></a>`pandas.DataFrame.sort_index(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-sort-index-axis-0"></a>`pandas.DataFrame.sort_index(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-sort-index-axis-1"></a>`pandas.DataFrame.sort_index(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-sort-index-ignore-index-false"></a>`pandas.DataFrame.sort_index(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-sort-index-ignore-index-true"></a>`pandas.DataFrame.sort_index(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-sort-index-inplace-false"></a>`pandas.DataFrame.sort_index(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-sort-index-inplace-true"></a>`pandas.DataFrame.sort_index(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-sort-index-kind-heapsort"></a>`pandas.DataFrame.sort_index(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="dataframe-sort-index-kind-mergesort"></a>`pandas.DataFrame.sort_index(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="dataframe-sort-index-kind-quicksort"></a>`pandas.DataFrame.sort_index(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="dataframe-sort-index-kind-stable"></a>`pandas.DataFrame.sort_index(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="dataframe-sort-index-na-position-first"></a>`pandas.DataFrame.sort_index(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration, manual
- [ ] <a id="dataframe-sort-index-na-position-last"></a>`pandas.DataFrame.sort_index(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. annotation, declaration, manual
- [ ] <a id="dataframe-sort-index-sort-remaining-false"></a>`pandas.DataFrame.sort_index(sort_remaining=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-sort-index-sort-remaining-true"></a>`pandas.DataFrame.sort_index(sort_remaining=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, declaration, manual

<a id="section-pandas-dataframe-sort-values"></a>

## [`pandas.DataFrame.sort_values`](../../reference/frame.md#dataframe-sort-values)

- [ ] <a id="dataframe-sort-values-ascending-false"></a>`pandas.DataFrame.sort_values(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="dataframe-sort-values-ascending-true"></a>`pandas.DataFrame.sort_values(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="dataframe-sort-values-axis-columns"></a>`pandas.DataFrame.sort_values(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-sort-values-axis-index"></a>`pandas.DataFrame.sort_values(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-sort-values-axis-rows"></a>`pandas.DataFrame.sort_values(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-sort-values-axis-0"></a>`pandas.DataFrame.sort_values(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-sort-values-axis-1"></a>`pandas.DataFrame.sort_values(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-sort-values-ignore-index-false"></a>`pandas.DataFrame.sort_values(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-sort-values-ignore-index-true"></a>`pandas.DataFrame.sort_values(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-sort-values-inplace-false"></a>`pandas.DataFrame.sort_values(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-sort-values-inplace-true"></a>`pandas.DataFrame.sort_values(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, declaration, manual
- [ ] <a id="dataframe-sort-values-kind-heapsort"></a>`pandas.DataFrame.sort_values(kind='heapsort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="dataframe-sort-values-kind-mergesort"></a>`pandas.DataFrame.sort_values(kind='mergesort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="dataframe-sort-values-kind-quicksort"></a>`pandas.DataFrame.sort_values(kind='quicksort')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="dataframe-sort-values-kind-stable"></a>`pandas.DataFrame.sort_values(kind='stable')` Inspect the selected implementation and verify its documented guarantees on ties and boundary inputs. annotation, declaration, manual
- [ ] <a id="dataframe-sort-values-na-position-first"></a>`pandas.DataFrame.sort_values(na_position='first')` Check relative order and stability of missing and tied entries in both sort directions. declaration, manual
- [ ] <a id="dataframe-sort-values-na-position-last"></a>`pandas.DataFrame.sort_values(na_position='last')` Check relative order and stability of missing and tied entries in both sort directions. declaration, manual

<a id="section-pandas-dataframe-squeeze"></a>

## [`pandas.DataFrame.squeeze`](../../reference/frame.md#dataframe-squeeze)

- [ ] <a id="dataframe-squeeze-axis-columns"></a>`pandas.DataFrame.squeeze(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-squeeze-axis-index"></a>`pandas.DataFrame.squeeze(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-squeeze-axis-rows"></a>`pandas.DataFrame.squeeze(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-squeeze-axis-0"></a>`pandas.DataFrame.squeeze(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-squeeze-axis-1"></a>`pandas.DataFrame.squeeze(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-squeeze-axis-none"></a>`pandas.DataFrame.squeeze(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual

<a id="section-pandas-dataframe-stack"></a>

## [`pandas.DataFrame.stack`](../../reference/frame.md#dataframe-stack)

- [ ] <a id="dataframe-stack-dropna-false"></a>`pandas.DataFrame.stack(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, manual
- [ ] <a id="dataframe-stack-dropna-true"></a>`pandas.DataFrame.stack(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, manual
- [ ] <a id="dataframe-stack-future-stack-false"></a>`pandas.DataFrame.stack(future_stack=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-stack-future-stack-true"></a>`pandas.DataFrame.stack(future_stack=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-stack-sort-false"></a>`pandas.DataFrame.stack(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, manual
- [ ] <a id="dataframe-stack-sort-true"></a>`pandas.DataFrame.stack(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, manual

<a id="section-pandas-dataframe-std"></a>

## [`pandas.DataFrame.std`](../../reference/frame.md#dataframe-std)

- [ ] <a id="dataframe-std-axis-columns"></a>`pandas.DataFrame.std(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-std-axis-index"></a>`pandas.DataFrame.std(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-std-axis-rows"></a>`pandas.DataFrame.std(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-std-axis-0"></a>`pandas.DataFrame.std(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-std-axis-1"></a>`pandas.DataFrame.std(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-std-numeric-only-false"></a>`pandas.DataFrame.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-std-numeric-only-true"></a>`pandas.DataFrame.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-std-skipna-false"></a>`pandas.DataFrame.std(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-std-skipna-true"></a>`pandas.DataFrame.std(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual

<a id="section-pandas-dataframe-sub"></a>

## [`pandas.DataFrame.sub`](../../reference/frame.md#dataframe-sub)

- [ ] <a id="dataframe-sub-axis-columns"></a>`pandas.DataFrame.sub(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-sub-axis-index"></a>`pandas.DataFrame.sub(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-sub-axis-rows"></a>`pandas.DataFrame.sub(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-sub-axis-0"></a>`pandas.DataFrame.sub(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-sub-axis-1"></a>`pandas.DataFrame.sub(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-sum"></a>

## [`pandas.DataFrame.sum`](../../reference/frame.md#dataframe-sum)

- [ ] <a id="dataframe-sum-axis-columns"></a>`pandas.DataFrame.sum(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-sum-axis-index"></a>`pandas.DataFrame.sum(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-sum-axis-rows"></a>`pandas.DataFrame.sum(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-sum-axis-0"></a>`pandas.DataFrame.sum(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-sum-axis-1"></a>`pandas.DataFrame.sum(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-sum-numeric-only-false"></a>`pandas.DataFrame.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-sum-numeric-only-true"></a>`pandas.DataFrame.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="dataframe-sum-skipna-false"></a>`pandas.DataFrame.sum(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual
- [ ] <a id="dataframe-sum-skipna-true"></a>`pandas.DataFrame.sum(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, manual

<a id="section-pandas-dataframe-swaplevel"></a>

## [`pandas.DataFrame.swaplevel`](../../reference/frame.md#dataframe-swaplevel)

- [ ] <a id="dataframe-swaplevel-axis-columns"></a>`pandas.DataFrame.swaplevel(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-swaplevel-axis-index"></a>`pandas.DataFrame.swaplevel(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-swaplevel-axis-rows"></a>`pandas.DataFrame.swaplevel(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-swaplevel-axis-0"></a>`pandas.DataFrame.swaplevel(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-swaplevel-axis-1"></a>`pandas.DataFrame.swaplevel(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-swaplevel-i-columns"></a>`pandas.DataFrame.swaplevel(i='columns')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-swaplevel-i-index"></a>`pandas.DataFrame.swaplevel(i='index')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-swaplevel-i-rows"></a>`pandas.DataFrame.swaplevel(i='rows')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-swaplevel-j-columns"></a>`pandas.DataFrame.swaplevel(j='columns')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-swaplevel-j-index"></a>`pandas.DataFrame.swaplevel(j='index')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-swaplevel-j-rows"></a>`pandas.DataFrame.swaplevel(j='rows')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-dataframe-take"></a>

## [`pandas.DataFrame.take`](../../reference/frame.md#dataframe-take)

- [ ] <a id="dataframe-take-axis-columns"></a>`pandas.DataFrame.take(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-take-axis-index"></a>`pandas.DataFrame.take(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-take-axis-rows"></a>`pandas.DataFrame.take(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-take-axis-0"></a>`pandas.DataFrame.take(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-take-axis-1"></a>`pandas.DataFrame.take(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-to-dict"></a>

## [`pandas.DataFrame.to_dict`](../../reference/frame.md#dataframe-to-dict)

- [ ] <a id="dataframe-to-dict-index-false"></a>`pandas.DataFrame.to_dict(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-dict-index-true"></a>`pandas.DataFrame.to_dict(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-dict-orient-dict"></a>`pandas.DataFrame.to_dict(orient='dict')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation, declaration, manual, manual list
- [ ] <a id="dataframe-to-dict-orient-index"></a>`pandas.DataFrame.to_dict(orient='index')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation, declaration, manual, manual list
- [ ] <a id="dataframe-to-dict-orient-list"></a>`pandas.DataFrame.to_dict(orient='list')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation, declaration, manual, manual list
- [ ] <a id="dataframe-to-dict-orient-records"></a>`pandas.DataFrame.to_dict(orient='records')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation, declaration, manual, manual list
- [ ] <a id="dataframe-to-dict-orient-series"></a>`pandas.DataFrame.to_dict(orient='series')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation, declaration, manual, manual list
- [ ] <a id="dataframe-to-dict-orient-split"></a>`pandas.DataFrame.to_dict(orient='split')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation, declaration, manual, manual list
- [ ] <a id="dataframe-to-dict-orient-tight"></a>`pandas.DataFrame.to_dict(orient='tight')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation, declaration, manual, manual list

<a id="section-pandas-dataframe-to-hdf"></a>

## [`pandas.DataFrame.to_hdf`](../../reference/frame.md#dataframe-to-hdf)

- [ ] <a id="dataframe-to-hdf-append-false"></a>`pandas.DataFrame.to_hdf(append=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-to-hdf-append-true"></a>`pandas.DataFrame.to_hdf(append=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-to-hdf-complib-blosc"></a>`pandas.DataFrame.to_hdf(complib='blosc')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-to-hdf-complib-bzip2"></a>`pandas.DataFrame.to_hdf(complib='bzip2')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-to-hdf-complib-lzo"></a>`pandas.DataFrame.to_hdf(complib='lzo')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-to-hdf-complib-zlib"></a>`pandas.DataFrame.to_hdf(complib='zlib')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-to-hdf-complib-none"></a>`pandas.DataFrame.to_hdf(complib=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-hdf-data-columns-none"></a>`pandas.DataFrame.to_hdf(data_columns=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-hdf-data-columns-true"></a>`pandas.DataFrame.to_hdf(data_columns=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-hdf-dropna-false"></a>`pandas.DataFrame.to_hdf(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, manual
- [ ] <a id="dataframe-to-hdf-dropna-true"></a>`pandas.DataFrame.to_hdf(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, manual
- [ ] <a id="dataframe-to-hdf-errors-backslashreplace"></a>`pandas.DataFrame.to_hdf(errors='backslashreplace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="dataframe-to-hdf-errors-ignore"></a>`pandas.DataFrame.to_hdf(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="dataframe-to-hdf-errors-namereplace"></a>`pandas.DataFrame.to_hdf(errors='namereplace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="dataframe-to-hdf-errors-replace"></a>`pandas.DataFrame.to_hdf(errors='replace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="dataframe-to-hdf-errors-strict"></a>`pandas.DataFrame.to_hdf(errors='strict')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="dataframe-to-hdf-errors-surrogateescape"></a>`pandas.DataFrame.to_hdf(errors='surrogateescape')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="dataframe-to-hdf-errors-xmlcharrefreplace"></a>`pandas.DataFrame.to_hdf(errors='xmlcharrefreplace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation
- [ ] <a id="dataframe-to-hdf-format-fixed"></a>`pandas.DataFrame.to_hdf(format='fixed')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual, manual list
- [ ] <a id="dataframe-to-hdf-format-table"></a>`pandas.DataFrame.to_hdf(format='table')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual, manual list
- [ ] <a id="dataframe-to-hdf-format-none"></a>`pandas.DataFrame.to_hdf(format=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-to-hdf-index-false"></a>`pandas.DataFrame.to_hdf(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="dataframe-to-hdf-index-true"></a>`pandas.DataFrame.to_hdf(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="dataframe-to-hdf-mode-a"></a>`pandas.DataFrame.to_hdf(mode='a')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual, manual list
- [ ] <a id="dataframe-to-hdf-mode-r"></a>`pandas.DataFrame.to_hdf(mode='r+')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual, manual list
- [ ] <a id="dataframe-to-hdf-mode-w"></a>`pandas.DataFrame.to_hdf(mode='w')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual, manual list

<a id="section-pandas-dataframe-to-markdown"></a>

## [`pandas.DataFrame.to_markdown`](../../reference/frame.md#dataframe-to-markdown)

- [ ] <a id="dataframe-to-markdown-index-false"></a>`pandas.DataFrame.to_markdown(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-markdown-index-true"></a>`pandas.DataFrame.to_markdown(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual

<a id="section-pandas-dataframe-to-numpy"></a>

## [`pandas.DataFrame.to_numpy`](../../reference/frame.md#dataframe-to-numpy)

- [ ] <a id="dataframe-to-numpy-copy-false"></a>`pandas.DataFrame.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual
- [ ] <a id="dataframe-to-numpy-copy-true"></a>`pandas.DataFrame.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, boolean default, manual

<a id="section-pandas-dataframe-to-period"></a>

## [`pandas.DataFrame.to_period`](../../reference/frame.md#dataframe-to-period)

- [ ] <a id="dataframe-to-period-axis-columns"></a>`pandas.DataFrame.to_period(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-to-period-axis-index"></a>`pandas.DataFrame.to_period(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-to-period-axis-rows"></a>`pandas.DataFrame.to_period(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-to-period-axis-0"></a>`pandas.DataFrame.to_period(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-to-period-axis-1"></a>`pandas.DataFrame.to_period(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-to-period-copy-false"></a>`pandas.DataFrame.to_period(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-to-period-copy-true"></a>`pandas.DataFrame.to_period(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-dataframe-to-records"></a>

## [`pandas.DataFrame.to_records`](../../reference/frame.md#dataframe-to-records)

- [ ] <a id="dataframe-to-records-index-false"></a>`pandas.DataFrame.to_records(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="dataframe-to-records-index-true"></a>`pandas.DataFrame.to_records(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual

<a id="section-pandas-dataframe-to-string"></a>

## [`pandas.DataFrame.to_string`](../../reference/frame.md#dataframe-to-string)

- [ ] <a id="dataframe-to-string-header-false"></a>`pandas.DataFrame.to_string(header=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-string-header-true"></a>`pandas.DataFrame.to_string(header=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-string-index-false"></a>`pandas.DataFrame.to_string(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-string-index-true"></a>`pandas.DataFrame.to_string(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-string-index-names-false"></a>`pandas.DataFrame.to_string(index_names=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-string-index-names-true"></a>`pandas.DataFrame.to_string(index_names=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-string-show-dimensions-false"></a>`pandas.DataFrame.to_string(show_dimensions=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-string-show-dimensions-true"></a>`pandas.DataFrame.to_string(show_dimensions=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-string-sparsify-false"></a>`pandas.DataFrame.to_string(sparsify=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="dataframe-to-string-sparsify-none"></a>`pandas.DataFrame.to_string(sparsify=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-string-sparsify-true"></a>`pandas.DataFrame.to_string(sparsify=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual

<a id="section-pandas-dataframe-to-timestamp"></a>

## [`pandas.DataFrame.to_timestamp`](../../reference/frame.md#dataframe-to-timestamp)

- [ ] <a id="dataframe-to-timestamp-axis-columns"></a>`pandas.DataFrame.to_timestamp(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-to-timestamp-axis-index"></a>`pandas.DataFrame.to_timestamp(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-to-timestamp-axis-rows"></a>`pandas.DataFrame.to_timestamp(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-to-timestamp-axis-0"></a>`pandas.DataFrame.to_timestamp(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-to-timestamp-axis-1"></a>`pandas.DataFrame.to_timestamp(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-to-timestamp-copy-false"></a>`pandas.DataFrame.to_timestamp(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-to-timestamp-copy-true"></a>`pandas.DataFrame.to_timestamp(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-to-timestamp-how-e"></a>`pandas.DataFrame.to_timestamp(how='e')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-to-timestamp-how-end"></a>`pandas.DataFrame.to_timestamp(how='end')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-to-timestamp-how-s"></a>`pandas.DataFrame.to_timestamp(how='s')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-to-timestamp-how-start"></a>`pandas.DataFrame.to_timestamp(how='start')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual

<a id="section-pandas-dataframe-transform"></a>

## [`pandas.DataFrame.transform`](../../reference/frame.md#dataframe-transform)

- [ ] <a id="dataframe-transform-axis-columns"></a>`pandas.DataFrame.transform(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-transform-axis-index"></a>`pandas.DataFrame.transform(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-transform-axis-rows"></a>`pandas.DataFrame.transform(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-transform-axis-0"></a>`pandas.DataFrame.transform(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-transform-axis-1"></a>`pandas.DataFrame.transform(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-transpose"></a>

## [`pandas.DataFrame.transpose`](../../reference/frame.md#dataframe-transpose)

- [ ] <a id="dataframe-transpose-copy-false"></a>`pandas.DataFrame.transpose(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-transpose-copy-true"></a>`pandas.DataFrame.transpose(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-dataframe-truediv"></a>

## [`pandas.DataFrame.truediv`](../../reference/frame.md#dataframe-truediv)

- [ ] <a id="dataframe-truediv-axis-columns"></a>`pandas.DataFrame.truediv(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-truediv-axis-index"></a>`pandas.DataFrame.truediv(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-truediv-axis-rows"></a>`pandas.DataFrame.truediv(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-truediv-axis-0"></a>`pandas.DataFrame.truediv(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-truediv-axis-1"></a>`pandas.DataFrame.truediv(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual

<a id="section-pandas-dataframe-truncate"></a>

## [`pandas.DataFrame.truncate`](../../reference/frame.md#dataframe-truncate)

- [ ] <a id="dataframe-truncate-axis-columns"></a>`pandas.DataFrame.truncate(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-truncate-axis-index"></a>`pandas.DataFrame.truncate(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-truncate-axis-rows"></a>`pandas.DataFrame.truncate(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-truncate-axis-0"></a>`pandas.DataFrame.truncate(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-truncate-axis-1"></a>`pandas.DataFrame.truncate(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-truncate-axis-none"></a>`pandas.DataFrame.truncate(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-truncate-copy-false"></a>`pandas.DataFrame.truncate(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-truncate-copy-true"></a>`pandas.DataFrame.truncate(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-dataframe-tz-convert"></a>

## [`pandas.DataFrame.tz_convert`](../../reference/frame.md#dataframe-tz-convert)

- [ ] <a id="dataframe-tz-convert-axis-columns"></a>`pandas.DataFrame.tz_convert(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-tz-convert-axis-index"></a>`pandas.DataFrame.tz_convert(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-tz-convert-axis-rows"></a>`pandas.DataFrame.tz_convert(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-tz-convert-axis-0"></a>`pandas.DataFrame.tz_convert(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-tz-convert-axis-1"></a>`pandas.DataFrame.tz_convert(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-tz-convert-copy-false"></a>`pandas.DataFrame.tz_convert(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-tz-convert-copy-true"></a>`pandas.DataFrame.tz_convert(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual

<a id="section-pandas-dataframe-tz-localize"></a>

## [`pandas.DataFrame.tz_localize`](../../reference/frame.md#dataframe-tz-localize)

- [ ] <a id="dataframe-tz-localize-ambiguous-nat"></a>`pandas.DataFrame.tz_localize(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="dataframe-tz-localize-ambiguous-infer"></a>`pandas.DataFrame.tz_localize(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="dataframe-tz-localize-ambiguous-raise"></a>`pandas.DataFrame.tz_localize(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="dataframe-tz-localize-ambiguous-false"></a>`pandas.DataFrame.tz_localize(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="dataframe-tz-localize-ambiguous-true"></a>`pandas.DataFrame.tz_localize(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="dataframe-tz-localize-axis-columns"></a>`pandas.DataFrame.tz_localize(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-tz-localize-axis-index"></a>`pandas.DataFrame.tz_localize(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-tz-localize-axis-rows"></a>`pandas.DataFrame.tz_localize(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-tz-localize-axis-0"></a>`pandas.DataFrame.tz_localize(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-tz-localize-axis-1"></a>`pandas.DataFrame.tz_localize(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-tz-localize-copy-false"></a>`pandas.DataFrame.tz_localize(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-tz-localize-copy-true"></a>`pandas.DataFrame.tz_localize(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="dataframe-tz-localize-nonexistent-nat"></a>`pandas.DataFrame.tz_localize(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="dataframe-tz-localize-nonexistent-raise"></a>`pandas.DataFrame.tz_localize(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="dataframe-tz-localize-nonexistent-shift-backward"></a>`pandas.DataFrame.tz_localize(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="dataframe-tz-localize-nonexistent-shift-forward"></a>`pandas.DataFrame.tz_localize(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list

<a id="section-pandas-dataframe-unstack"></a>

## [`pandas.DataFrame.unstack`](../../reference/frame.md#dataframe-unstack)

- [ ] <a id="dataframe-unstack-sort-false"></a>`pandas.DataFrame.unstack(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="dataframe-unstack-sort-true"></a>`pandas.DataFrame.unstack(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-dataframe-update"></a>

## [`pandas.DataFrame.update`](../../reference/frame.md#dataframe-update)

- [ ] <a id="dataframe-update-errors-ignore"></a>`pandas.DataFrame.update(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, manual
- [ ] <a id="dataframe-update-errors-raise"></a>`pandas.DataFrame.update(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, manual
- [ ] <a id="dataframe-update-join-left"></a>`pandas.DataFrame.update(join='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="dataframe-update-overwrite-false"></a>`pandas.DataFrame.update(overwrite=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-update-overwrite-true"></a>`pandas.DataFrame.update(overwrite=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-value-counts"></a>

## [`pandas.DataFrame.value_counts`](../../reference/frame.md#dataframe-value-counts)

- [ ] <a id="dataframe-value-counts-ascending-false"></a>`pandas.DataFrame.value_counts(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="dataframe-value-counts-ascending-true"></a>`pandas.DataFrame.value_counts(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="dataframe-value-counts-dropna-false"></a>`pandas.DataFrame.value_counts(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="dataframe-value-counts-dropna-true"></a>`pandas.DataFrame.value_counts(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="dataframe-value-counts-normalize-false"></a>`pandas.DataFrame.value_counts(normalize=False)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default, manual
- [ ] <a id="dataframe-value-counts-normalize-true"></a>`pandas.DataFrame.value_counts(normalize=True)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default, manual
- [ ] <a id="dataframe-value-counts-sort-false"></a>`pandas.DataFrame.value_counts(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="dataframe-value-counts-sort-true"></a>`pandas.DataFrame.value_counts(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-dataframe-var"></a>

## [`pandas.DataFrame.var`](../../reference/frame.md#dataframe-var)

- [ ] <a id="dataframe-var-axis-columns"></a>`pandas.DataFrame.var(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-var-axis-index"></a>`pandas.DataFrame.var(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="dataframe-var-axis-rows"></a>`pandas.DataFrame.var(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="dataframe-var-axis-0"></a>`pandas.DataFrame.var(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-var-axis-1"></a>`pandas.DataFrame.var(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-var-numeric-only-false"></a>`pandas.DataFrame.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-var-numeric-only-true"></a>`pandas.DataFrame.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-var-skipna-false"></a>`pandas.DataFrame.var(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-var-skipna-true"></a>`pandas.DataFrame.var(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default, declaration, manual

<a id="section-pandas-dataframe-where"></a>

## [`pandas.DataFrame.where`](../../reference/frame.md#dataframe-where)

- [ ] <a id="dataframe-where-axis-columns"></a>`pandas.DataFrame.where(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-where-axis-index"></a>`pandas.DataFrame.where(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-where-axis-rows"></a>`pandas.DataFrame.where(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-where-axis-none"></a>`pandas.DataFrame.where(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-where-cond-false"></a>`pandas.DataFrame.where(cond=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="dataframe-where-cond-true"></a>`pandas.DataFrame.where(cond=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="dataframe-where-inplace-false"></a>`pandas.DataFrame.where(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual
- [ ] <a id="dataframe-where-inplace-true"></a>`pandas.DataFrame.where(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default, manual

<a id="section-pandas-dataframe-xs"></a>

## [`pandas.DataFrame.xs`](../../reference/frame.md#dataframe-xs)

- [ ] <a id="dataframe-xs-axis-columns"></a>`pandas.DataFrame.xs(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-xs-axis-index"></a>`pandas.DataFrame.xs(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, manual
- [ ] <a id="dataframe-xs-axis-rows"></a>`pandas.DataFrame.xs(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-xs-axis-0"></a>`pandas.DataFrame.xs(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-xs-axis-1"></a>`pandas.DataFrame.xs(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring, manual
- [ ] <a id="dataframe-xs-drop-level-false"></a>`pandas.DataFrame.xs(drop_level=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-xs-drop-level-true"></a>`pandas.DataFrame.xs(drop_level=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
