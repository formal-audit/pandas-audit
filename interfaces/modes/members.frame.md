# Parameter choices for Other members in frame

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[DataFrame.__array__](#section-pandas-dataframe-array) · [DataFrame._pad_or_backfill](#section-pandas-dataframe-pad-or-backfill) · [DataFrame._reduce](#section-pandas-dataframe-reduce) · [DataFrame.divide](#section-pandas-dataframe-divide) · [DataFrame.multiply](#section-pandas-dataframe-multiply) · [DataFrame.plot.__call__](#section-pandas-dataframe-plot-call) · [DataFrame.subtract](#section-pandas-dataframe-subtract)

<a id="section-pandas-dataframe-array"></a>

## [`pandas.DataFrame.__array__`](../../objects/pandas/DataFrame.md#dataframe-array)

- [ ] <a id="dataframe-array-copy-false"></a>`pandas.DataFrame.__array__(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="dataframe-array-copy-none"></a>`pandas.DataFrame.__array__(copy=None)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation
- [ ] <a id="dataframe-array-copy-true"></a>`pandas.DataFrame.__array__(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation

<a id="section-pandas-dataframe-pad-or-backfill"></a>

## [`pandas.DataFrame._pad_or_backfill`](../../objects/pandas/DataFrame.md#dataframe-pad-or-backfill)

- [ ] <a id="dataframe-pad-or-backfill-axis-columns"></a>`pandas.DataFrame._pad_or_backfill(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-pad-or-backfill-axis-index"></a>`pandas.DataFrame._pad_or_backfill(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-pad-or-backfill-axis-rows"></a>`pandas.DataFrame._pad_or_backfill(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-pad-or-backfill-axis-none"></a>`pandas.DataFrame._pad_or_backfill(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-pad-or-backfill-inplace-false"></a>`pandas.DataFrame._pad_or_backfill(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default
- [ ] <a id="dataframe-pad-or-backfill-inplace-true"></a>`pandas.DataFrame._pad_or_backfill(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default
- [ ] <a id="dataframe-pad-or-backfill-limit-area-inside"></a>`pandas.DataFrame._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="dataframe-pad-or-backfill-limit-area-outside"></a>`pandas.DataFrame._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="dataframe-pad-or-backfill-limit-area-none"></a>`pandas.DataFrame._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="dataframe-pad-or-backfill-method-backfill"></a>`pandas.DataFrame._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="dataframe-pad-or-backfill-method-bfill"></a>`pandas.DataFrame._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="dataframe-pad-or-backfill-method-ffill"></a>`pandas.DataFrame._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="dataframe-pad-or-backfill-method-pad"></a>`pandas.DataFrame._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-dataframe-reduce"></a>

## [`pandas.DataFrame._reduce`](../../objects/pandas/DataFrame.md#dataframe-reduce)

- [ ] <a id="dataframe-reduce-axis-columns"></a>`pandas.DataFrame._reduce(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-reduce-axis-index"></a>`pandas.DataFrame._reduce(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-reduce-axis-rows"></a>`pandas.DataFrame._reduce(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-reduce-numeric-only-false"></a>`pandas.DataFrame._reduce(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="dataframe-reduce-numeric-only-true"></a>`pandas.DataFrame._reduce(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="dataframe-reduce-skipna-false"></a>`pandas.DataFrame._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="dataframe-reduce-skipna-true"></a>`pandas.DataFrame._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-dataframe-divide"></a>

## [`pandas.DataFrame.divide`](../../objects/pandas/DataFrame.md#dataframe-divide)

- [ ] <a id="dataframe-divide-axis-columns"></a>`pandas.DataFrame.divide(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-divide-axis-index"></a>`pandas.DataFrame.divide(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-divide-axis-rows"></a>`pandas.DataFrame.divide(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-divide-axis-0"></a>`pandas.DataFrame.divide(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring
- [ ] <a id="dataframe-divide-axis-1"></a>`pandas.DataFrame.divide(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring

<a id="section-pandas-dataframe-multiply"></a>

## [`pandas.DataFrame.multiply`](../../objects/pandas/DataFrame.md#dataframe-multiply)

- [ ] <a id="dataframe-multiply-axis-columns"></a>`pandas.DataFrame.multiply(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-multiply-axis-index"></a>`pandas.DataFrame.multiply(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-multiply-axis-rows"></a>`pandas.DataFrame.multiply(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-multiply-axis-0"></a>`pandas.DataFrame.multiply(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring
- [ ] <a id="dataframe-multiply-axis-1"></a>`pandas.DataFrame.multiply(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring

<a id="section-pandas-dataframe-plot-call"></a>

## [`pandas.DataFrame.plot.__call__`](../../objects/pandas/DataFrame.plot.md#dataframe-plot-call)

- [ ] <a id="dataframe-plot-call-colorbar-false"></a>`pandas.DataFrame.plot.__call__(colorbar=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-colorbar-true"></a>`pandas.DataFrame.plot.__call__(colorbar=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-grid-false"></a>`pandas.DataFrame.plot.__call__(grid=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-grid-true"></a>`pandas.DataFrame.plot.__call__(grid=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-include-bool-false"></a>`pandas.DataFrame.plot.__call__(include_bool=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-include-bool-true"></a>`pandas.DataFrame.plot.__call__(include_bool=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-legend-reverse"></a>`pandas.DataFrame.plot.__call__(legend='reverse')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-legend-false"></a>`pandas.DataFrame.plot.__call__(legend=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-legend-true"></a>`pandas.DataFrame.plot.__call__(legend=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-loglog-sym"></a>`pandas.DataFrame.plot.__call__(loglog='sym')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-loglog-false"></a>`pandas.DataFrame.plot.__call__(loglog=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-loglog-true"></a>`pandas.DataFrame.plot.__call__(loglog=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-logx-sym"></a>`pandas.DataFrame.plot.__call__(logx='sym')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-logx-false"></a>`pandas.DataFrame.plot.__call__(logx=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-logx-true"></a>`pandas.DataFrame.plot.__call__(logx=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-logy-sym"></a>`pandas.DataFrame.plot.__call__(logy='sym')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-logy-false"></a>`pandas.DataFrame.plot.__call__(logy=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-logy-true"></a>`pandas.DataFrame.plot.__call__(logy=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-mark-right-false"></a>`pandas.DataFrame.plot.__call__(mark_right=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-mark-right-true"></a>`pandas.DataFrame.plot.__call__(mark_right=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-secondary-y-false"></a>`pandas.DataFrame.plot.__call__(secondary_y=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-secondary-y-true"></a>`pandas.DataFrame.plot.__call__(secondary_y=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-sharex-false"></a>`pandas.DataFrame.plot.__call__(sharex=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-sharex-true"></a>`pandas.DataFrame.plot.__call__(sharex=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-sharey-false"></a>`pandas.DataFrame.plot.__call__(sharey=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-sharey-true"></a>`pandas.DataFrame.plot.__call__(sharey=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-stacked-false"></a>`pandas.DataFrame.plot.__call__(stacked=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-stacked-true"></a>`pandas.DataFrame.plot.__call__(stacked=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-subplots-false"></a>`pandas.DataFrame.plot.__call__(subplots=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-subplots-true"></a>`pandas.DataFrame.plot.__call__(subplots=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-table-false"></a>`pandas.DataFrame.plot.__call__(table=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-table-true"></a>`pandas.DataFrame.plot.__call__(table=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-use-index-false"></a>`pandas.DataFrame.plot.__call__(use_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dataframe-plot-call-use-index-true"></a>`pandas.DataFrame.plot.__call__(use_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-dataframe-subtract"></a>

## [`pandas.DataFrame.subtract`](../../objects/pandas/DataFrame.md#dataframe-subtract)

- [ ] <a id="dataframe-subtract-axis-columns"></a>`pandas.DataFrame.subtract(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-subtract-axis-index"></a>`pandas.DataFrame.subtract(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-subtract-axis-rows"></a>`pandas.DataFrame.subtract(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="dataframe-subtract-axis-0"></a>`pandas.DataFrame.subtract(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring
- [ ] <a id="dataframe-subtract-axis-1"></a>`pandas.DataFrame.subtract(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring
