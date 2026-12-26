# `pandas.Series.str`

[All topics](../../README.md) · [Owner](../../reference/series.md#series-str) · [Object index](../README.md) · [Audit guide](../../guide.md)

Compare descriptor availability and failures on compatible, mixed and empty dtypes. Check preservation of the parent index.

[Manual entries](#section-manual-entries) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.Series.str.capitalize`](../../reference/series.md#series-str-capitalize)
- [`pandas.Series.str.casefold`](../../reference/series.md#series-str-casefold)
- [`pandas.Series.str.cat`](../../reference/series.md#series-str-cat)
- [`pandas.Series.str.center`](../../reference/series.md#series-str-center)
- [`pandas.Series.str.contains`](../../reference/series.md#series-str-contains)
- [`pandas.Series.str.count`](../../reference/series.md#series-str-count)
- [`pandas.Series.str.decode`](../../reference/series.md#series-str-decode)
- [`pandas.Series.str.encode`](../../reference/series.md#series-str-encode)
- [`pandas.Series.str.endswith`](../../reference/series.md#series-str-endswith)
- [`pandas.Series.str.extract`](../../reference/series.md#series-str-extract)
- [`pandas.Series.str.extractall`](../../reference/series.md#series-str-extractall)
- [`pandas.Series.str.find`](../../reference/series.md#series-str-find)
- [`pandas.Series.str.findall`](../../reference/series.md#series-str-findall)
- [`pandas.Series.str.fullmatch`](../../reference/series.md#series-str-fullmatch)
- [`pandas.Series.str.get`](../../reference/series.md#series-str-get)
- [`pandas.Series.str.get_dummies`](../../reference/series.md#series-str-get-dummies)
- [`pandas.Series.str.index`](../../reference/series.md#series-str-index)
- [`pandas.Series.str.isalnum`](../../reference/series.md#series-str-isalnum)
- [`pandas.Series.str.isalpha`](../../reference/series.md#series-str-isalpha)
- [`pandas.Series.str.isascii`](../../reference/series.md#series-str-isascii)
- [`pandas.Series.str.isdecimal`](../../reference/series.md#series-str-isdecimal)
- [`pandas.Series.str.isdigit`](../../reference/series.md#series-str-isdigit)
- [`pandas.Series.str.islower`](../../reference/series.md#series-str-islower)
- [`pandas.Series.str.isnumeric`](../../reference/series.md#series-str-isnumeric)
- [`pandas.Series.str.isspace`](../../reference/series.md#series-str-isspace)
- [`pandas.Series.str.istitle`](../../reference/series.md#series-str-istitle)
- [`pandas.Series.str.isupper`](../../reference/series.md#series-str-isupper)
- [`pandas.Series.str.join`](../../reference/series.md#series-str-join)
- [`pandas.Series.str.len`](../../reference/series.md#series-str-len)
- [`pandas.Series.str.ljust`](../../reference/series.md#series-str-ljust)
- [`pandas.Series.str.lower`](../../reference/series.md#series-str-lower)
- [`pandas.Series.str.lstrip`](../../reference/series.md#series-str-lstrip)
- [`pandas.Series.str.match`](../../reference/series.md#series-str-match)
- [`pandas.Series.str.normalize`](../../reference/series.md#series-str-normalize)
- [`pandas.Series.str.pad`](../../reference/series.md#series-str-pad)
- [`pandas.Series.str.partition`](../../reference/series.md#series-str-partition)
- [`pandas.Series.str.removeprefix`](../../reference/series.md#series-str-removeprefix)
- [`pandas.Series.str.removesuffix`](../../reference/series.md#series-str-removesuffix)
- [`pandas.Series.str.repeat`](../../reference/series.md#series-str-repeat)
- [`pandas.Series.str.replace`](../../reference/series.md#series-str-replace)
- [`pandas.Series.str.rfind`](../../reference/series.md#series-str-rfind)
- [`pandas.Series.str.rindex`](../../reference/series.md#series-str-rindex)
- [`pandas.Series.str.rjust`](../../reference/series.md#series-str-rjust)
- [`pandas.Series.str.rpartition`](../../reference/series.md#series-str-rpartition)
- [`pandas.Series.str.rsplit`](../../reference/series.md#series-str-rsplit)
- [`pandas.Series.str.rstrip`](../../reference/series.md#series-str-rstrip)
- [`pandas.Series.str.slice`](../../reference/series.md#series-str-slice)
- [`pandas.Series.str.slice_replace`](../../reference/series.md#series-str-slice-replace)
- [`pandas.Series.str.split`](../../reference/series.md#series-str-split)
- [`pandas.Series.str.startswith`](../../reference/series.md#series-str-startswith)
- [`pandas.Series.str.strip`](../../reference/series.md#series-str-strip)
- [`pandas.Series.str.swapcase`](../../reference/series.md#series-str-swapcase)
- [`pandas.Series.str.title`](../../reference/series.md#series-str-title)
- [`pandas.Series.str.translate`](../../reference/series.md#series-str-translate)
- [`pandas.Series.str.upper`](../../reference/series.md#series-str-upper)
- [`pandas.Series.str.wrap`](../../reference/series.md#series-str-wrap)
- [`pandas.Series.str.zfill`](../../reference/series.md#series-str-zfill)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="series-str-getitem"></a>[`pandas.Series.str.__getitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/strings/accessor.py#L253) Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_str_accessor.py#L14)
- [ ] <a id="series-str-iter"></a>[`pandas.Series.str.__iter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/strings/accessor.py#L257) Compare iteration order, labels and values with direct indexing, including duplicates and empty input. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_str_accessor.py#L14)
- [ ] <a id="series-str-setattr"></a>[`pandas.Series.str.__setattr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L158) Inspect label and attribute collisions, assignment behavior and invalidation of cached metadata. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_str_accessor.py#L14)
