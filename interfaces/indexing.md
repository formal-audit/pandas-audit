# Selection and assignment

[All topics](../README.md) · [Index](README.md) · [Evidence](members.csv) · [Audit guide](../guide.md)

Use the same logical data with distinct labels and positions. Include chained access, missing values and shared buffers.

[Categorical](#section-pandas-categorical) · [DataFrame](#section-pandas-dataframe) · [Index](#section-pandas-index) · [IndexSlice](#section-pandas-indexslice) · [MultiIndex](#section-pandas-multiindex) · [Series](#section-pandas-series) · [Series.list](#section-pandas-series-list) · [api.extensions.ExtensionArray](#section-pandas-api-extensions-extensionarray) · [api.typing.DataFrameGroupBy](#section-pandas-api-typing-dataframegroupby) · [api.typing.Expanding](#section-pandas-api-typing-expanding) · [api.typing.Resampler](#section-pandas-api-typing-resampler) · [api.typing.Rolling](#section-pandas-api-typing-rolling) · [api.typing.SeriesGroupBy](#section-pandas-api-typing-seriesgroupby)

<a id="section-pandas-categorical"></a>

## [`pandas.Categorical`](../reference/arrays.md#categorical)

- [ ] <a id="categorical-key"></a>`pandas.Categorical[key]` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.
- [ ] <a id="categorical-key-value"></a>`pandas.Categorical[key] = value` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.

<a id="section-pandas-dataframe"></a>

## [`pandas.DataFrame`](../reference/frame.md#dataframe)

- [ ] <a id="del-pandas-dataframe-key"></a>`del pandas.DataFrame[key]` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.
- [ ] <a id="dataframe-key"></a>`pandas.DataFrame[key]` Compare scalar keys, lists, slices, callables and reordered boolean masks. Verify the result type, shared data and alignment.
- [ ] <a id="dataframe-key-value"></a>`pandas.DataFrame[key] = value` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.
- [ ] <a id="dataframe-at-key"></a>[`pandas.DataFrame.at[key]`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.DataFrame.at.html#pandas.DataFrame.at) Verify scalar read and write on both axes. Exercise repeated labels, negative positions and out-of-bounds keys.
- [ ] <a id="dataframe-at-key-value"></a>[`pandas.DataFrame.at[key] = value`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.DataFrame.at.html#pandas.DataFrame.at) Verify scalar read and write on both axes. Exercise repeated labels, negative positions and out-of-bounds keys. Check alignment of the assigned values, dtype compatibility, parent mutation and isolation of earlier views.
- [ ] <a id="dataframe-iat-key"></a>[`pandas.DataFrame.iat[key]`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.DataFrame.iat.html#pandas.DataFrame.iat) Verify scalar read and write on both axes. Exercise repeated labels, negative positions and out-of-bounds keys.
- [ ] <a id="dataframe-iat-key-value"></a>[`pandas.DataFrame.iat[key] = value`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.DataFrame.iat.html#pandas.DataFrame.iat) Verify scalar read and write on both axes. Exercise repeated labels, negative positions and out-of-bounds keys. Check alignment of the assigned values, dtype compatibility, parent mutation and isolation of earlier views.
- [ ] <a id="dataframe-iloc-key"></a>[`pandas.DataFrame.iloc[key]`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.DataFrame.iloc.html#pandas.DataFrame.iloc) Check half-open positional slices, negative positions, bounds and assignment independent of input labels.
- [ ] <a id="dataframe-iloc-key-value"></a>[`pandas.DataFrame.iloc[key] = value`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.DataFrame.iloc.html#pandas.DataFrame.iloc) Check half-open positional slices, negative positions, bounds and assignment independent of input labels. Check alignment of the assigned values, dtype compatibility, parent mutation and isolation of earlier views.
- [ ] <a id="dataframe-loc-key"></a>[`pandas.DataFrame.loc[key]`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.DataFrame.loc.html#pandas.DataFrame.loc) Check inclusive label slices, aligned boolean masks and assignment with permuted labels. Test duplicate and absent keys.
- [ ] <a id="dataframe-loc-key-value"></a>[`pandas.DataFrame.loc[key] = value`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.DataFrame.loc.html#pandas.DataFrame.loc) Check inclusive label slices, aligned boolean masks and assignment with permuted labels. Test duplicate and absent keys. Check alignment of the assigned values, dtype compatibility, parent mutation and isolation of earlier views.

<a id="section-pandas-index"></a>

## [`pandas.Index`](../reference/indexing.md#index)

- [ ] <a id="index-key"></a>`pandas.Index[key]` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.
- [ ] <a id="index-key-value"></a>`pandas.Index[key] = value` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.

<a id="section-pandas-indexslice"></a>

## [`pandas.IndexSlice`](../reference/indexing.md#indexslice)

- [ ] <a id="indexslice-key"></a>`pandas.IndexSlice[key]` Compare the constructed key with explicit slices and tuples, including open bounds, steps and missing labels.

<a id="section-pandas-multiindex"></a>

## [`pandas.MultiIndex`](../reference/indexing.md#multiindex)

- [ ] <a id="multiindex-key"></a>`pandas.MultiIndex[key]` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.
- [ ] <a id="multiindex-key-value"></a>`pandas.MultiIndex[key] = value` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.

<a id="section-pandas-series"></a>

## [`pandas.Series`](../reference/series.md#series)

- [ ] <a id="del-pandas-series-key"></a>`del pandas.Series[key]` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.
- [ ] <a id="series-key"></a>`pandas.Series[key]` Compare scalar keys, lists, slices, callables and reordered boolean masks. Verify the result type, shared data and alignment.
- [ ] <a id="series-key-value"></a>`pandas.Series[key] = value` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.
- [ ] <a id="series-at-key"></a>[`pandas.Series.at[key]`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.Series.at.html#pandas.Series.at) Verify scalar read and write on both axes. Exercise repeated labels, negative positions and out-of-bounds keys.
- [ ] <a id="series-at-key-value"></a>[`pandas.Series.at[key] = value`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.Series.at.html#pandas.Series.at) Verify scalar read and write on both axes. Exercise repeated labels, negative positions and out-of-bounds keys. Check alignment of the assigned values, dtype compatibility, parent mutation and isolation of earlier views.
- [ ] <a id="series-iat-key"></a>[`pandas.Series.iat[key]`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.Series.iat.html#pandas.Series.iat) Verify scalar read and write on both axes. Exercise repeated labels, negative positions and out-of-bounds keys.
- [ ] <a id="series-iat-key-value"></a>[`pandas.Series.iat[key] = value`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.Series.iat.html#pandas.Series.iat) Verify scalar read and write on both axes. Exercise repeated labels, negative positions and out-of-bounds keys. Check alignment of the assigned values, dtype compatibility, parent mutation and isolation of earlier views.
- [ ] <a id="series-iloc-key"></a>[`pandas.Series.iloc[key]`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.Series.iloc.html#pandas.Series.iloc) Check half-open positional slices, negative positions, bounds and assignment independent of input labels.
- [ ] <a id="series-iloc-key-value"></a>[`pandas.Series.iloc[key] = value`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.Series.iloc.html#pandas.Series.iloc) Check half-open positional slices, negative positions, bounds and assignment independent of input labels. Check alignment of the assigned values, dtype compatibility, parent mutation and isolation of earlier views.
- [ ] <a id="series-loc-key"></a>[`pandas.Series.loc[key]`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.Series.loc.html#pandas.Series.loc) Check inclusive label slices, aligned boolean masks and assignment with permuted labels. Test duplicate and absent keys.
- [ ] <a id="series-loc-key-value"></a>[`pandas.Series.loc[key] = value`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.Series.loc.html#pandas.Series.loc) Check inclusive label slices, aligned boolean masks and assignment with permuted labels. Test duplicate and absent keys. Check alignment of the assigned values, dtype compatibility, parent mutation and isolation of earlier views.

<a id="section-pandas-series-list"></a>

## [`pandas.Series.list`](../objects/pandas/Series.md#series-list)

- [ ] <a id="series-list-key"></a>[`pandas.Series.list[key]`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.Series.list.__getitem__.html#pandas.Series.list.__getitem__) Compare positive and negative positions, slices, missing rows, empty sequences and out-of-bounds selection.

<a id="section-pandas-api-extensions-extensionarray"></a>

## [`pandas.api.extensions.ExtensionArray`](../reference/extensions.md#api-extensions-extensionarray)

- [ ] <a id="api-extensions-extensionarray-key"></a>`pandas.api.extensions.ExtensionArray[key]` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.
- [ ] <a id="api-extensions-extensionarray-key-value"></a>`pandas.api.extensions.ExtensionArray[key] = value` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.

<a id="section-pandas-api-typing-dataframegroupby"></a>

## [`pandas.api.typing.DataFrameGroupBy`](../modules/pandas.api.typing.md#api-typing-dataframegroupby)

- [ ] <a id="api-typing-dataframegroupby-key"></a>`pandas.api.typing.DataFrameGroupBy[key]` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.
- [ ] <a id="api-typing-dataframegroupby-nth-key"></a>[`pandas.api.typing.DataFrameGroupBy.nth[key]`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.api.typing.DataFrameGroupBy.nth.html#pandas.api.typing.DataFrameGroupBy.nth) Compare slices, position lists and negative positions with row selection within each group. Check duplicate positions.

<a id="section-pandas-api-typing-expanding"></a>

## [`pandas.api.typing.Expanding`](../modules/pandas.api.typing.md#api-typing-expanding)

- [ ] <a id="api-typing-expanding-key"></a>`pandas.api.typing.Expanding[key]` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.

<a id="section-pandas-api-typing-resampler"></a>

## [`pandas.api.typing.Resampler`](../modules/pandas.api.typing.md#api-typing-resampler)

- [ ] <a id="api-typing-resampler-key"></a>`pandas.api.typing.Resampler[key]` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.

<a id="section-pandas-api-typing-rolling"></a>

## [`pandas.api.typing.Rolling`](../modules/pandas.api.typing.md#api-typing-rolling)

- [ ] <a id="api-typing-rolling-key"></a>`pandas.api.typing.Rolling[key]` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.

<a id="section-pandas-api-typing-seriesgroupby"></a>

## [`pandas.api.typing.SeriesGroupBy`](../modules/pandas.api.typing.md#api-typing-seriesgroupby)

- [ ] <a id="api-typing-seriesgroupby-key"></a>`pandas.api.typing.SeriesGroupBy[key]` Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.
- [ ] <a id="api-typing-seriesgroupby-nth-key"></a>[`pandas.api.typing.SeriesGroupBy.nth[key]`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.api.typing.SeriesGroupBy.nth.html#pandas.api.typing.SeriesGroupBy.nth) Compare slices, position lists and negative positions with row selection within each group. Check duplicate positions.
