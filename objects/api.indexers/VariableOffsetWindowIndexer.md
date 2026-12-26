# `pandas.api.indexers.VariableOffsetWindowIndexer`

[All topics](../../README.md) · [Owner](../../reference/window.md#api-indexers-variableoffsetwindowindexer) · [Object index](../README.md) · [Audit guide](../../guide.md)

Enumerate half-open bounds. Check monotonicity assumptions, clipped edges, centering, closure and step.

[Manual entries](#section-manual-entries) · [Properties and attributes](#section-properties-and-attributes)

<a id="section-manual-entries"></a>

## Manual entries

- [ ] <a id="api-indexers-variableoffsetwindowindexer-get-window-bounds"></a>[`pandas.api.indexers.VariableOffsetWindowIndexer.get_window_bounds`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.api.indexers.VariableOffsetWindowIndexer.html#pandas.api.indexers.VariableOffsetWindowIndexer) Enumerate half-open bounds. Check monotonicity assumptions, clipped edges, centering, closure and step. [Choices](../../interfaces/modes/members.window.md#api-indexers-variableoffsetwindowindexer-get-window-bounds-center-false) · [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L297) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_base_indexer.py#L19)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="api-indexers-variableoffsetwindowindexer-index"></a>[`pandas.api.indexers.VariableOffsetWindowIndexer.index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L292) (observed) Compare axis order and names against the source. Test replacement with a length mismatch and duplicate labels. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/indexes/base_class/test_constructors.py#L46)
- [ ] <a id="api-indexers-variableoffsetwindowindexer-index-array"></a>[`pandas.api.indexers.VariableOffsetWindowIndexer.index_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L75) (observed) Compare explicit and inferred window positions and check empty, short and irregularly spaced input. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_base_indexer.py#L268)
- [ ] <a id="api-indexers-variableoffsetwindowindexer-offset"></a>[`pandas.api.indexers.VariableOffsetWindowIndexer.offset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L295) (observed) Reconstruct valid business days and intraday adjustments. Check duplicate holidays, weekend overlap and immutability. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/indexes/categorical/test_category.py#L405)
- [ ] <a id="api-indexers-variableoffsetwindowindexer-window-size"></a>[`pandas.api.indexers.VariableOffsetWindowIndexer.window_size`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L76) (observed) Compare explicit and inferred window positions and check empty, short and irregularly spaced input. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/window/test_base_indexer.py#L52)
