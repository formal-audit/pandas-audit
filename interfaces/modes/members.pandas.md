# Parameter choices for Other members in pandas

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[CategoricalIndex.str.cat](#section-pandas-categoricalindex-str-cat) · [CategoricalIndex.str.contains](#section-pandas-categoricalindex-str-contains) · [CategoricalIndex.str.endswith](#section-pandas-categoricalindex-str-endswith) · [CategoricalIndex.str.extract](#section-pandas-categoricalindex-str-extract) · [CategoricalIndex.str.fullmatch](#section-pandas-categoricalindex-str-fullmatch) · [CategoricalIndex.str.match](#section-pandas-categoricalindex-str-match) · [CategoricalIndex.str.normalize](#section-pandas-categoricalindex-str-normalize) · [CategoricalIndex.str.pad](#section-pandas-categoricalindex-str-pad) · [CategoricalIndex.str.partition](#section-pandas-categoricalindex-str-partition) · [CategoricalIndex.str.replace](#section-pandas-categoricalindex-str-replace) · [CategoricalIndex.str.rpartition](#section-pandas-categoricalindex-str-rpartition) · [CategoricalIndex.str.rsplit](#section-pandas-categoricalindex-str-rsplit) · [CategoricalIndex.str.split](#section-pandas-categoricalindex-str-split) · [CategoricalIndex.str.startswith](#section-pandas-categoricalindex-str-startswith) · [CategoricalIndex.str.wrap](#section-pandas-categoricalindex-str-wrap) · [DateOffset](#section-pandas-dateoffset) · [HDFStore](#section-pandas-hdfstore) · [HDFStore.open](#section-pandas-hdfstore-open) · [to_pickle](#section-pandas-to-pickle)

<a id="section-pandas-categoricalindex-str-cat"></a>

## [`pandas.CategoricalIndex.str.cat`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-cat)

- [ ] <a id="categoricalindex-str-cat-join-inner"></a>`pandas.CategoricalIndex.str.cat(join='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="categoricalindex-str-cat-join-left"></a>`pandas.CategoricalIndex.str.cat(join='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="categoricalindex-str-cat-join-outer"></a>`pandas.CategoricalIndex.str.cat(join='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation
- [ ] <a id="categoricalindex-str-cat-join-right"></a>`pandas.CategoricalIndex.str.cat(join='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation

<a id="section-pandas-categoricalindex-str-contains"></a>

## [`pandas.CategoricalIndex.str.contains`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-contains)

- [ ] <a id="categoricalindex-str-contains-case-false"></a>`pandas.CategoricalIndex.str.contains(case=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default
- [ ] <a id="categoricalindex-str-contains-case-true"></a>`pandas.CategoricalIndex.str.contains(case=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default
- [ ] <a id="categoricalindex-str-contains-regex-false"></a>`pandas.CategoricalIndex.str.contains(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default
- [ ] <a id="categoricalindex-str-contains-regex-true"></a>`pandas.CategoricalIndex.str.contains(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default

<a id="section-pandas-categoricalindex-str-endswith"></a>

## [`pandas.CategoricalIndex.str.endswith`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-endswith)

- [ ] <a id="categoricalindex-str-endswith-na-false"></a>`pandas.CategoricalIndex.str.endswith(na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="categoricalindex-str-endswith-na-true"></a>`pandas.CategoricalIndex.str.endswith(na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-categoricalindex-str-extract"></a>

## [`pandas.CategoricalIndex.str.extract`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-extract)

- [ ] <a id="categoricalindex-str-extract-expand-false"></a>`pandas.CategoricalIndex.str.extract(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default
- [ ] <a id="categoricalindex-str-extract-expand-true"></a>`pandas.CategoricalIndex.str.extract(expand=True)` Check the result type and the return on omission. Enumerate matches and captured groups. Check optional groups, nonmatching rows, index repetition and column names. [`pandas.DataFrame`](../../reference/frame.md#dataframe) · annotation, boolean default

<a id="section-pandas-categoricalindex-str-fullmatch"></a>

## [`pandas.CategoricalIndex.str.fullmatch`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-fullmatch)

- [ ] <a id="categoricalindex-str-fullmatch-case-false"></a>`pandas.CategoricalIndex.str.fullmatch(case=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default
- [ ] <a id="categoricalindex-str-fullmatch-case-true"></a>`pandas.CategoricalIndex.str.fullmatch(case=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default

<a id="section-pandas-categoricalindex-str-match"></a>

## [`pandas.CategoricalIndex.str.match`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-match)

- [ ] <a id="categoricalindex-str-match-case-false"></a>`pandas.CategoricalIndex.str.match(case=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation
- [ ] <a id="categoricalindex-str-match-case-true"></a>`pandas.CategoricalIndex.str.match(case=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation

<a id="section-pandas-categoricalindex-str-normalize"></a>

## [`pandas.CategoricalIndex.str.normalize`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-normalize)

- [ ] <a id="categoricalindex-str-normalize-form-nfc"></a>`pandas.CategoricalIndex.str.normalize(form='NFC')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="categoricalindex-str-normalize-form-nfd"></a>`pandas.CategoricalIndex.str.normalize(form='NFD')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="categoricalindex-str-normalize-form-nfkc"></a>`pandas.CategoricalIndex.str.normalize(form='NFKC')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="categoricalindex-str-normalize-form-nfkd"></a>`pandas.CategoricalIndex.str.normalize(form='NFKD')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-categoricalindex-str-pad"></a>

## [`pandas.CategoricalIndex.str.pad`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-pad)

- [ ] <a id="categoricalindex-str-pad-side-both"></a>`pandas.CategoricalIndex.str.pad(side='both')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="categoricalindex-str-pad-side-left"></a>`pandas.CategoricalIndex.str.pad(side='left')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation
- [ ] <a id="categoricalindex-str-pad-side-right"></a>`pandas.CategoricalIndex.str.pad(side='right')` Enumerate the boundary positions on exact ties, outside the data and in an empty input. annotation

<a id="section-pandas-categoricalindex-str-partition"></a>

## [`pandas.CategoricalIndex.str.partition`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-partition)

- [ ] <a id="categoricalindex-str-partition-expand-false"></a>`pandas.CategoricalIndex.str.partition(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default
- [ ] <a id="categoricalindex-str-partition-expand-true"></a>`pandas.CategoricalIndex.str.partition(expand=True)` Compare the levels with Python string partitioning in each direction, including a missing separator and a missing input. [`pandas.MultiIndex`](../../reference/indexing.md#multiindex) · annotation, boolean default

<a id="section-pandas-categoricalindex-str-replace"></a>

## [`pandas.CategoricalIndex.str.replace`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-replace)

- [ ] <a id="categoricalindex-str-replace-case-false"></a>`pandas.CategoricalIndex.str.replace(case=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation
- [ ] <a id="categoricalindex-str-replace-case-none"></a>`pandas.CategoricalIndex.str.replace(case=None)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation
- [ ] <a id="categoricalindex-str-replace-case-true"></a>`pandas.CategoricalIndex.str.replace(case=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation
- [ ] <a id="categoricalindex-str-replace-regex-false"></a>`pandas.CategoricalIndex.str.replace(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default
- [ ] <a id="categoricalindex-str-replace-regex-true"></a>`pandas.CategoricalIndex.str.replace(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation, boolean default

<a id="section-pandas-categoricalindex-str-rpartition"></a>

## [`pandas.CategoricalIndex.str.rpartition`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-rpartition)

- [ ] <a id="categoricalindex-str-rpartition-expand-false"></a>`pandas.CategoricalIndex.str.rpartition(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default
- [ ] <a id="categoricalindex-str-rpartition-expand-true"></a>`pandas.CategoricalIndex.str.rpartition(expand=True)` Compare the levels with Python string partitioning in each direction, including a missing separator and a missing input. [`pandas.MultiIndex`](../../reference/indexing.md#multiindex) · annotation, boolean default

<a id="section-pandas-categoricalindex-str-rsplit"></a>

## [`pandas.CategoricalIndex.str.rsplit`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-rsplit)

- [ ] <a id="categoricalindex-str-rsplit-expand-false"></a>`pandas.CategoricalIndex.str.rsplit(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default
- [ ] <a id="categoricalindex-str-rsplit-expand-true"></a>`pandas.CategoricalIndex.str.rsplit(expand=True)` Compare splitting into several levels with a single output field. Check the index type, missing values and padding for unequal lengths. [`pandas.MultiIndex`](../../reference/indexing.md#multiindex) · annotation, boolean default

<a id="section-pandas-categoricalindex-str-split"></a>

## [`pandas.CategoricalIndex.str.split`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-split)

- [ ] <a id="categoricalindex-str-split-expand-false"></a>`pandas.CategoricalIndex.str.split(expand=False)` Check resulting object type, width, padding, field names and index alignment on ragged and empty inputs. annotation, boolean default
- [ ] <a id="categoricalindex-str-split-expand-true"></a>`pandas.CategoricalIndex.str.split(expand=True)` Compare splitting into several levels with a single output field. Check the index type, missing values and padding for unequal lengths. [`pandas.MultiIndex`](../../reference/indexing.md#multiindex) · annotation, boolean default
- [ ] <a id="categoricalindex-str-split-regex-false"></a>`pandas.CategoricalIndex.str.split(regex=False)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation
- [ ] <a id="categoricalindex-str-split-regex-none"></a>`pandas.CategoricalIndex.str.split(regex=None)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation
- [ ] <a id="categoricalindex-str-split-regex-true"></a>`pandas.CategoricalIndex.str.split(regex=True)` Contrast literal metacharacters with patterns, Unicode case behavior, missing strings and empty matches. annotation

<a id="section-pandas-categoricalindex-str-startswith"></a>

## [`pandas.CategoricalIndex.str.startswith`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-startswith)

- [ ] <a id="categoricalindex-str-startswith-na-false"></a>`pandas.CategoricalIndex.str.startswith(na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="categoricalindex-str-startswith-na-true"></a>`pandas.CategoricalIndex.str.startswith(na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation

<a id="section-pandas-categoricalindex-str-wrap"></a>

## [`pandas.CategoricalIndex.str.wrap`](../../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-wrap)

- [ ] <a id="categoricalindex-str-wrap-break-long-words-false"></a>`pandas.CategoricalIndex.str.wrap(break_long_words=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="categoricalindex-str-wrap-break-long-words-true"></a>`pandas.CategoricalIndex.str.wrap(break_long_words=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="categoricalindex-str-wrap-break-on-hyphens-false"></a>`pandas.CategoricalIndex.str.wrap(break_on_hyphens=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="categoricalindex-str-wrap-break-on-hyphens-true"></a>`pandas.CategoricalIndex.str.wrap(break_on_hyphens=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="categoricalindex-str-wrap-drop-whitespace-false"></a>`pandas.CategoricalIndex.str.wrap(drop_whitespace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="categoricalindex-str-wrap-drop-whitespace-true"></a>`pandas.CategoricalIndex.str.wrap(drop_whitespace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="categoricalindex-str-wrap-expand-tabs-false"></a>`pandas.CategoricalIndex.str.wrap(expand_tabs=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="categoricalindex-str-wrap-expand-tabs-true"></a>`pandas.CategoricalIndex.str.wrap(expand_tabs=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="categoricalindex-str-wrap-fix-sentence-endings-false"></a>`pandas.CategoricalIndex.str.wrap(fix_sentence_endings=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="categoricalindex-str-wrap-fix-sentence-endings-true"></a>`pandas.CategoricalIndex.str.wrap(fix_sentence_endings=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="categoricalindex-str-wrap-replace-whitespace-false"></a>`pandas.CategoricalIndex.str.wrap(replace_whitespace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="categoricalindex-str-wrap-replace-whitespace-true"></a>`pandas.CategoricalIndex.str.wrap(replace_whitespace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-dateoffset"></a>

## [`pandas.DateOffset`](../../modules/pandas.md#dateoffset)

- [ ] <a id="dateoffset-normalize-false"></a>`pandas.DateOffset(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring
- [ ] <a id="dateoffset-normalize-true"></a>`pandas.DateOffset(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. docstring
- [ ] <a id="dateoffset-weekday-0"></a>`pandas.DateOffset(weekday=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dateoffset-weekday-1"></a>`pandas.DateOffset(weekday=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="dateoffset-weekday-6"></a>`pandas.DateOffset(weekday=6)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-hdfstore"></a>

## [`pandas.HDFStore`](../../modules/pandas.md#hdfstore)

- [ ] <a id="hdfstore-complib-blosc"></a>`pandas.HDFStore(complib='blosc')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="hdfstore-complib-bzip2"></a>`pandas.HDFStore(complib='bzip2')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="hdfstore-complib-lzo"></a>`pandas.HDFStore(complib='lzo')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="hdfstore-complib-zlib"></a>`pandas.HDFStore(complib='zlib')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="hdfstore-fletcher32-false"></a>`pandas.HDFStore(fletcher32=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="hdfstore-fletcher32-true"></a>`pandas.HDFStore(fletcher32=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="hdfstore-mode-a"></a>`pandas.HDFStore(mode='a')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="hdfstore-mode-r"></a>`pandas.HDFStore(mode='r')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="hdfstore-mode-r-2"></a>`pandas.HDFStore(mode='r+')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="hdfstore-mode-w"></a>`pandas.HDFStore(mode='w')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-hdfstore-open"></a>

## [`pandas.HDFStore.open`](../../objects/pandas/HDFStore.md#hdfstore-open)

- [ ] <a id="hdfstore-open-mode-a"></a>`pandas.HDFStore.open(mode='a')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="hdfstore-open-mode-r"></a>`pandas.HDFStore.open(mode='r')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="hdfstore-open-mode-r-2"></a>`pandas.HDFStore.open(mode='r+')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="hdfstore-open-mode-w"></a>`pandas.HDFStore.open(mode='w')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-to-pickle"></a>

## [`pandas.to_pickle`](../../modules/pandas.md#to-pickle)

- [ ] <a id="to-pickle-compression-bz2"></a>`pandas.to_pickle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="to-pickle-compression-gzip"></a>`pandas.to_pickle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="to-pickle-compression-infer"></a>`pandas.to_pickle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="to-pickle-compression-tar"></a>`pandas.to_pickle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="to-pickle-compression-xz"></a>`pandas.to_pickle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="to-pickle-compression-zip"></a>`pandas.to_pickle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="to-pickle-compression-zstd"></a>`pandas.to_pickle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
