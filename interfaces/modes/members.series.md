# Parameter choices for Other members in series

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[Flags.__setitem__](#section-pandas-flags-setitem) · [Index.str.cat](#section-pandas-index-str-cat) · [Index.str.contains](#section-pandas-index-str-contains) · [Index.str.endswith](#section-pandas-index-str-endswith) · [Index.str.extract](#section-pandas-index-str-extract) · [Index.str.fullmatch](#section-pandas-index-str-fullmatch) · [Index.str.match](#section-pandas-index-str-match) · [Index.str.normalize](#section-pandas-index-str-normalize) · [Index.str.pad](#section-pandas-index-str-pad) · [Index.str.partition](#section-pandas-index-str-partition) · [Index.str.replace](#section-pandas-index-str-replace) · [Index.str.rpartition](#section-pandas-index-str-rpartition) · [Index.str.rsplit](#section-pandas-index-str-rsplit) · [Index.str.split](#section-pandas-index-str-split) · [Index.str.startswith](#section-pandas-index-str-startswith) · [Index.str.wrap](#section-pandas-index-str-wrap) · [Series._pad_or_backfill](#section-pandas-series-pad-or-backfill) · [Series._reduce](#section-pandas-series-reduce) · [Series.divide](#section-pandas-series-divide) · [Series.dt.asfreq](#section-pandas-series-dt-asfreq) · [Series.dt.to_timestamp](#section-pandas-series-dt-to-timestamp) · [Series.multiply](#section-pandas-series-multiply) · [Series.plot.__call__](#section-pandas-series-plot-call) · [Series.subtract](#section-pandas-series-subtract)

<a id="section-pandas-flags-setitem"></a>

## [`pandas.Flags.__setitem__`](../../objects/pandas/Flags.md#flags-setitem)

- [ ] <a id="flags-setitem-value-false"></a>`pandas.Flags.__setitem__(value=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="flags-setitem-value-true"></a>`pandas.Flags.__setitem__(value=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-index-str-cat"></a>

## [`pandas.Index.str.cat`](../../objects/pandas/Index.str.md#index-str-cat)

- [ ] <a id="index-str-cat-join-inner"></a>`pandas.Index.str.cat(join='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="index-str-cat-join-left"></a>`pandas.Index.str.cat(join='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="index-str-cat-join-outer"></a>`pandas.Index.str.cat(join='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="index-str-cat-join-right"></a>`pandas.Index.str.cat(join='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation

<a id="section-pandas-index-str-contains"></a>

## [`pandas.Index.str.contains`](../../objects/pandas/Index.str.md#index-str-contains)

- [ ] <a id="index-str-contains-case-false"></a>`pandas.Index.str.contains(case=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default
- [ ] <a id="index-str-contains-case-true"></a>`pandas.Index.str.contains(case=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default
- [ ] <a id="index-str-contains-regex-false"></a>`pandas.Index.str.contains(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default
- [ ] <a id="index-str-contains-regex-true"></a>`pandas.Index.str.contains(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default

<a id="section-pandas-index-str-endswith"></a>

## [`pandas.Index.str.endswith`](../../objects/pandas/Index.str.md#index-str-endswith)

- [ ] <a id="index-str-endswith-na-false"></a>`pandas.Index.str.endswith(na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="index-str-endswith-na-true"></a>`pandas.Index.str.endswith(na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-index-str-extract"></a>

## [`pandas.Index.str.extract`](../../objects/pandas/Index.str.md#index-str-extract)

- [ ] <a id="index-str-extract-expand-false"></a>`pandas.Index.str.extract(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default
- [ ] <a id="index-str-extract-expand-true"></a>`pandas.Index.str.extract(expand=True)` Check the result type and the return on omission. Enumerate matches and captured groups. Check optional groups, nonmatching rows, index repetition and column names. [`pandas.DataFrame`](../../reference/frame.md#dataframe) · annotation, boolean default

<a id="section-pandas-index-str-fullmatch"></a>

## [`pandas.Index.str.fullmatch`](../../objects/pandas/Index.str.md#index-str-fullmatch)

- [ ] <a id="index-str-fullmatch-case-false"></a>`pandas.Index.str.fullmatch(case=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default
- [ ] <a id="index-str-fullmatch-case-true"></a>`pandas.Index.str.fullmatch(case=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default

<a id="section-pandas-index-str-match"></a>

## [`pandas.Index.str.match`](../../objects/pandas/Index.str.md#index-str-match)

- [ ] <a id="index-str-match-case-false"></a>`pandas.Index.str.match(case=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation
- [ ] <a id="index-str-match-case-true"></a>`pandas.Index.str.match(case=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation

<a id="section-pandas-index-str-normalize"></a>

## [`pandas.Index.str.normalize`](../../objects/pandas/Index.str.md#index-str-normalize)

- [ ] <a id="index-str-normalize-form-nfc"></a>`pandas.Index.str.normalize(form='NFC')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="index-str-normalize-form-nfd"></a>`pandas.Index.str.normalize(form='NFD')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="index-str-normalize-form-nfkc"></a>`pandas.Index.str.normalize(form='NFKC')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="index-str-normalize-form-nfkd"></a>`pandas.Index.str.normalize(form='NFKD')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-index-str-pad"></a>

## [`pandas.Index.str.pad`](../../objects/pandas/Index.str.md#index-str-pad)

- [ ] <a id="index-str-pad-side-both"></a>`pandas.Index.str.pad(side='both')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="index-str-pad-side-left"></a>`pandas.Index.str.pad(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="index-str-pad-side-right"></a>`pandas.Index.str.pad(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-index-str-partition"></a>

## [`pandas.Index.str.partition`](../../objects/pandas/Index.str.md#index-str-partition)

- [ ] <a id="index-str-partition-expand-false"></a>`pandas.Index.str.partition(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default
- [ ] <a id="index-str-partition-expand-true"></a>`pandas.Index.str.partition(expand=True)` Compare the levels with Python string partitioning in each direction, including a missing separator and a missing input. [`pandas.MultiIndex`](../../reference/indexing.md#multiindex) · annotation, boolean default

<a id="section-pandas-index-str-replace"></a>

## [`pandas.Index.str.replace`](../../objects/pandas/Index.str.md#index-str-replace)

- [ ] <a id="index-str-replace-case-false"></a>`pandas.Index.str.replace(case=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation
- [ ] <a id="index-str-replace-case-none"></a>`pandas.Index.str.replace(case=None)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation
- [ ] <a id="index-str-replace-case-true"></a>`pandas.Index.str.replace(case=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation
- [ ] <a id="index-str-replace-regex-false"></a>`pandas.Index.str.replace(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default
- [ ] <a id="index-str-replace-regex-true"></a>`pandas.Index.str.replace(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default

<a id="section-pandas-index-str-rpartition"></a>

## [`pandas.Index.str.rpartition`](../../objects/pandas/Index.str.md#index-str-rpartition)

- [ ] <a id="index-str-rpartition-expand-false"></a>`pandas.Index.str.rpartition(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default
- [ ] <a id="index-str-rpartition-expand-true"></a>`pandas.Index.str.rpartition(expand=True)` Compare the levels with Python string partitioning in each direction, including a missing separator and a missing input. [`pandas.MultiIndex`](../../reference/indexing.md#multiindex) · annotation, boolean default

<a id="section-pandas-index-str-rsplit"></a>

## [`pandas.Index.str.rsplit`](../../objects/pandas/Index.str.md#index-str-rsplit)

- [ ] <a id="index-str-rsplit-expand-false"></a>`pandas.Index.str.rsplit(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default
- [ ] <a id="index-str-rsplit-expand-true"></a>`pandas.Index.str.rsplit(expand=True)` Compare splitting into several levels with a single output field. Check the index type, missing values and padding for unequal lengths. [`pandas.MultiIndex`](../../reference/indexing.md#multiindex) · annotation, boolean default

<a id="section-pandas-index-str-split"></a>

## [`pandas.Index.str.split`](../../objects/pandas/Index.str.md#index-str-split)

- [ ] <a id="index-str-split-expand-false"></a>`pandas.Index.str.split(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default
- [ ] <a id="index-str-split-expand-true"></a>`pandas.Index.str.split(expand=True)` Compare splitting into several levels with a single output field. Check the index type, missing values and padding for unequal lengths. [`pandas.MultiIndex`](../../reference/indexing.md#multiindex) · annotation, boolean default
- [ ] <a id="index-str-split-regex-false"></a>`pandas.Index.str.split(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation
- [ ] <a id="index-str-split-regex-none"></a>`pandas.Index.str.split(regex=None)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation
- [ ] <a id="index-str-split-regex-true"></a>`pandas.Index.str.split(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation

<a id="section-pandas-index-str-startswith"></a>

## [`pandas.Index.str.startswith`](../../objects/pandas/Index.str.md#index-str-startswith)

- [ ] <a id="index-str-startswith-na-false"></a>`pandas.Index.str.startswith(na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="index-str-startswith-na-true"></a>`pandas.Index.str.startswith(na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-index-str-wrap"></a>

## [`pandas.Index.str.wrap`](../../objects/pandas/Index.str.md#index-str-wrap)

- [ ] <a id="index-str-wrap-break-long-words-false"></a>`pandas.Index.str.wrap(break_long_words=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="index-str-wrap-break-long-words-true"></a>`pandas.Index.str.wrap(break_long_words=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="index-str-wrap-break-on-hyphens-false"></a>`pandas.Index.str.wrap(break_on_hyphens=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="index-str-wrap-break-on-hyphens-true"></a>`pandas.Index.str.wrap(break_on_hyphens=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="index-str-wrap-drop-whitespace-false"></a>`pandas.Index.str.wrap(drop_whitespace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="index-str-wrap-drop-whitespace-true"></a>`pandas.Index.str.wrap(drop_whitespace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="index-str-wrap-expand-tabs-false"></a>`pandas.Index.str.wrap(expand_tabs=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="index-str-wrap-expand-tabs-true"></a>`pandas.Index.str.wrap(expand_tabs=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="index-str-wrap-fix-sentence-endings-false"></a>`pandas.Index.str.wrap(fix_sentence_endings=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="index-str-wrap-fix-sentence-endings-true"></a>`pandas.Index.str.wrap(fix_sentence_endings=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="index-str-wrap-replace-whitespace-false"></a>`pandas.Index.str.wrap(replace_whitespace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="index-str-wrap-replace-whitespace-true"></a>`pandas.Index.str.wrap(replace_whitespace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-series-pad-or-backfill"></a>

## [`pandas.Series._pad_or_backfill`](../../objects/pandas/Series.md#series-pad-or-backfill)

- [ ] <a id="series-pad-or-backfill-axis-columns"></a>`pandas.Series._pad_or_backfill(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-pad-or-backfill-axis-index"></a>`pandas.Series._pad_or_backfill(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-pad-or-backfill-axis-rows"></a>`pandas.Series._pad_or_backfill(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-pad-or-backfill-axis-none"></a>`pandas.Series._pad_or_backfill(axis=None)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-pad-or-backfill-inplace-false"></a>`pandas.Series._pad_or_backfill(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default
- [ ] <a id="series-pad-or-backfill-inplace-true"></a>`pandas.Series._pad_or_backfill(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, boolean default
- [ ] <a id="series-pad-or-backfill-limit-area-inside"></a>`pandas.Series._pad_or_backfill(limit_area='inside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="series-pad-or-backfill-limit-area-outside"></a>`pandas.Series._pad_or_backfill(limit_area='outside')` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="series-pad-or-backfill-limit-area-none"></a>`pandas.Series._pad_or_backfill(limit_area=None)` Put short and long gaps at both ends and inside a run. Check exact cutoff positions. annotation
- [ ] <a id="series-pad-or-backfill-method-backfill"></a>`pandas.Series._pad_or_backfill(method='backfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="series-pad-or-backfill-method-bfill"></a>`pandas.Series._pad_or_backfill(method='bfill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="series-pad-or-backfill-method-ffill"></a>`pandas.Series._pad_or_backfill(method='ffill')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation
- [ ] <a id="series-pad-or-backfill-method-pad"></a>`pandas.Series._pad_or_backfill(method='pad')` Compare extension dispatch with an explicit Python representation. Inspect null handling, return shape and dtype. annotation

<a id="section-pandas-series-reduce"></a>

## [`pandas.Series._reduce`](../../objects/pandas/Series.md#series-reduce)

- [ ] <a id="series-reduce-axis-columns"></a>`pandas.Series._reduce(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-reduce-axis-index"></a>`pandas.Series._reduce(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-reduce-axis-rows"></a>`pandas.Series._reduce(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-reduce-numeric-only-false"></a>`pandas.Series._reduce(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="series-reduce-numeric-only-true"></a>`pandas.Series._reduce(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default
- [ ] <a id="series-reduce-skipna-false"></a>`pandas.Series._reduce(skipna=False)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default
- [ ] <a id="series-reduce-skipna-true"></a>`pandas.Series._reduce(skipna=True)` Check mixed and all-missing slices, including extension-backed nulls. Verify the identity or propagation rule. annotation, boolean default

<a id="section-pandas-series-divide"></a>

## [`pandas.Series.divide`](../../objects/pandas/Series.md#series-divide)

- [ ] <a id="series-divide-axis-columns"></a>`pandas.Series.divide(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-divide-axis-index"></a>`pandas.Series.divide(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-divide-axis-rows"></a>`pandas.Series.divide(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-divide-axis-0"></a>`pandas.Series.divide(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring

<a id="section-pandas-series-dt-asfreq"></a>

## [`pandas.Series.dt.asfreq`](../../objects/pandas/Series.dt.md#series-dt-asfreq)

- [ ] <a id="series-dt-asfreq-how-e"></a>`pandas.Series.dt.asfreq(how='e')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring
- [ ] <a id="series-dt-asfreq-how-end"></a>`pandas.Series.dt.asfreq(how='end')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring
- [ ] <a id="series-dt-asfreq-how-s"></a>`pandas.Series.dt.asfreq(how='s')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring
- [ ] <a id="series-dt-asfreq-how-start"></a>`pandas.Series.dt.asfreq(how='start')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring

<a id="section-pandas-series-dt-to-timestamp"></a>

## [`pandas.Series.dt.to_timestamp`](../../objects/pandas/Series.dt.md#series-dt-to-timestamp)

- [ ] <a id="series-dt-to-timestamp-how-e"></a>`pandas.Series.dt.to_timestamp(how='e')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring
- [ ] <a id="series-dt-to-timestamp-how-end"></a>`pandas.Series.dt.to_timestamp(how='end')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring
- [ ] <a id="series-dt-to-timestamp-how-s"></a>`pandas.Series.dt.to_timestamp(how='s')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring
- [ ] <a id="series-dt-to-timestamp-how-start"></a>`pandas.Series.dt.to_timestamp(how='start')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring

<a id="section-pandas-series-multiply"></a>

## [`pandas.Series.multiply`](../../objects/pandas/Series.md#series-multiply)

- [ ] <a id="series-multiply-axis-columns"></a>`pandas.Series.multiply(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-multiply-axis-index"></a>`pandas.Series.multiply(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-multiply-axis-rows"></a>`pandas.Series.multiply(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-multiply-axis-0"></a>`pandas.Series.multiply(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring

<a id="section-pandas-series-plot-call"></a>

## [`pandas.Series.plot.__call__`](../../objects/pandas/Series.plot.md#series-plot-call)

- [ ] <a id="series-plot-call-colorbar-false"></a>`pandas.Series.plot.__call__(colorbar=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-colorbar-true"></a>`pandas.Series.plot.__call__(colorbar=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-grid-false"></a>`pandas.Series.plot.__call__(grid=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-grid-true"></a>`pandas.Series.plot.__call__(grid=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-include-bool-false"></a>`pandas.Series.plot.__call__(include_bool=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-include-bool-true"></a>`pandas.Series.plot.__call__(include_bool=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-legend-reverse"></a>`pandas.Series.plot.__call__(legend='reverse')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-legend-false"></a>`pandas.Series.plot.__call__(legend=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-legend-true"></a>`pandas.Series.plot.__call__(legend=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-loglog-sym"></a>`pandas.Series.plot.__call__(loglog='sym')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-loglog-false"></a>`pandas.Series.plot.__call__(loglog=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-loglog-true"></a>`pandas.Series.plot.__call__(loglog=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-logx-sym"></a>`pandas.Series.plot.__call__(logx='sym')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-logx-false"></a>`pandas.Series.plot.__call__(logx=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-logx-true"></a>`pandas.Series.plot.__call__(logx=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-logy-sym"></a>`pandas.Series.plot.__call__(logy='sym')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-logy-false"></a>`pandas.Series.plot.__call__(logy=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-logy-true"></a>`pandas.Series.plot.__call__(logy=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-mark-right-false"></a>`pandas.Series.plot.__call__(mark_right=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-mark-right-true"></a>`pandas.Series.plot.__call__(mark_right=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-secondary-y-false"></a>`pandas.Series.plot.__call__(secondary_y=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-secondary-y-true"></a>`pandas.Series.plot.__call__(secondary_y=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-sharex-false"></a>`pandas.Series.plot.__call__(sharex=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-sharex-true"></a>`pandas.Series.plot.__call__(sharex=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-sharey-false"></a>`pandas.Series.plot.__call__(sharey=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-sharey-true"></a>`pandas.Series.plot.__call__(sharey=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-stacked-false"></a>`pandas.Series.plot.__call__(stacked=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-stacked-true"></a>`pandas.Series.plot.__call__(stacked=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-subplots-false"></a>`pandas.Series.plot.__call__(subplots=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-subplots-true"></a>`pandas.Series.plot.__call__(subplots=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-table-false"></a>`pandas.Series.plot.__call__(table=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-table-true"></a>`pandas.Series.plot.__call__(table=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-use-index-false"></a>`pandas.Series.plot.__call__(use_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="series-plot-call-use-index-true"></a>`pandas.Series.plot.__call__(use_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-series-subtract"></a>

## [`pandas.Series.subtract`](../../objects/pandas/Series.md#series-subtract)

- [ ] <a id="series-subtract-axis-columns"></a>`pandas.Series.subtract(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-subtract-axis-index"></a>`pandas.Series.subtract(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-subtract-axis-rows"></a>`pandas.Series.subtract(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation
- [ ] <a id="series-subtract-axis-0"></a>`pandas.Series.subtract(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. docstring
