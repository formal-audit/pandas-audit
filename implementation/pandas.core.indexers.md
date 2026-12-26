# `pandas.core.indexers`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/core/indexers/__init__.py](#section-pandas-core-indexers-init-py) · [pandas/core/indexers/objects.py](#section-pandas-core-indexers-objects-py) · [pandas/core/indexers/utils.py](#section-pandas-core-indexers-utils-py)

<a id="section-pandas-core-indexers-init-py"></a>

## `pandas/core/indexers/__init__.py`

<a id="file-pandas-core-indexers-init-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/__init__.py)


<a id="section-pandas-core-indexers-objects-py"></a>

## `pandas/core/indexers/objects.py`

<a id="file-pandas-core-indexers-objects-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py)

- [ ] <a id="objects-py-baseindexer-l26"></a>[`BaseIndexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L26) (class) · [`pandas.api.indexers.BaseIndexer`](../reference/window.md#api-indexers-baseindexer)
- [ ] <a id="objects-py-baseindexer-init-l72"></a>[`BaseIndexer.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L72) (method)
- [ ] <a id="objects-py-baseindexer-get-window-bounds-l81"></a>[`BaseIndexer.get_window_bounds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L81) (method) · [`pandas.api.indexers.BaseIndexer.get_window_bounds`](../objects/api.indexers/BaseIndexer.md#api-indexers-baseindexer-get-window-bounds)
- [ ] <a id="objects-py-fixedwindowindexer-l113"></a>[`FixedWindowIndexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L113) (class)
- [ ] <a id="objects-py-fixedwindowindexer-get-window-bounds-l116"></a>[`FixedWindowIndexer.get_window_bounds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L116) (method)
- [ ] <a id="objects-py-variablewindowindexer-l163"></a>[`VariableWindowIndexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L163) (class)
- [ ] <a id="objects-py-variablewindowindexer-get-window-bounds-l166"></a>[`VariableWindowIndexer.get_window_bounds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L166) (method)
- [ ] <a id="objects-py-variableoffsetwindowindexer-l216"></a>[`VariableOffsetWindowIndexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L216) (class) · [`pandas.api.indexers.VariableOffsetWindowIndexer`](../reference/window.md#api-indexers-variableoffsetwindowindexer)
- [ ] <a id="objects-py-variableoffsetwindowindexer-init-l281"></a>[`VariableOffsetWindowIndexer.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L281) (method)
- [ ] <a id="objects-py-variableoffsetwindowindexer-get-window-bounds-l297"></a>[`VariableOffsetWindowIndexer.get_window_bounds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L297) (method) · [`pandas.api.indexers.VariableOffsetWindowIndexer.get_window_bounds`](../objects/api.indexers/VariableOffsetWindowIndexer.md#api-indexers-variableoffsetwindowindexer-get-window-bounds)
- [ ] <a id="objects-py-expandingindexer-l395"></a>[`ExpandingIndexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L395) (class)
- [ ] <a id="objects-py-expandingindexer-get-window-bounds-l398"></a>[`ExpandingIndexer.get_window_bounds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L398) (method)
- [ ] <a id="objects-py-fixedforwardwindowindexer-l434"></a>[`FixedForwardWindowIndexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L434) (class) · [`pandas.api.indexers.FixedForwardWindowIndexer`](../reference/window.md#api-indexers-fixedforwardwindowindexer)
- [ ] <a id="objects-py-fixedforwardwindowindexer-get-window-bounds-l483"></a>[`FixedForwardWindowIndexer.get_window_bounds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L483) (method) · [`pandas.api.indexers.FixedForwardWindowIndexer.get_window_bounds`](../objects/api.indexers/FixedForwardWindowIndexer.md#api-indexers-fixedforwardwindowindexer-get-window-bounds)
- [ ] <a id="objects-py-groupbyindexer-l529"></a>[`GroupByIndexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L529) (class)
- [ ] <a id="objects-py-groupbyindexer-init-l532"></a>[`GroupByIndexer.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L532) (method)
- [ ] <a id="objects-py-groupbyindexer-get-window-bounds-l568"></a>[`GroupByIndexer.get_window_bounds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L568) (method)
- [ ] <a id="objects-py-exponentialmovingwindowindexer-l642"></a>[`ExponentialMovingWindowIndexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L642) (class)
- [ ] <a id="objects-py-exponentialmovingwindowindexer-get-window-bounds-l645"></a>[`ExponentialMovingWindowIndexer.get_window_bounds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/objects.py#L645) (method)

<a id="section-pandas-core-indexers-utils-py"></a>

## `pandas/core/indexers/utils.py`

<a id="file-pandas-core-indexers-utils-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py)

- [ ] <a id="utils-py-is-valid-positional-slice-l40"></a>[`is_valid_positional_slice`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py#L40) (function)
- [ ] <a id="utils-py-is-list-like-indexer-l64"></a>[`is_list_like_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py#L64) (function)
- [ ] <a id="utils-py-is-scalar-indexer-l80"></a>[`is_scalar_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py#L80) (function)
- [ ] <a id="utils-py-is-empty-indexer-l102"></a>[`is_empty_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py#L102) (function)
- [ ] <a id="utils-py-check-setitem-lengths-l125"></a>[`check_setitem_lengths`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py#L125) (function)
- [ ] <a id="utils-py-validate-indices-l189"></a>[`validate_indices`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py#L189) (function)
- [ ] <a id="utils-py-maybe-convert-indices-l241"></a>[`maybe_convert_indices`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py#L241) (function)
- [ ] <a id="utils-py-length-of-indexer-l292"></a>[`length_of_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py#L292) (function)
- [ ] <a id="utils-py-disallow-ndim-indexing-l335"></a>[`disallow_ndim_indexing`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py#L335) (function)
- [ ] <a id="utils-py-unpack-1tuple-l350"></a>[`unpack_1tuple`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py#L350) (function)
- [ ] <a id="utils-py-check-key-length-l374"></a>[`check_key_length`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py#L374) (function)
- [ ] <a id="utils-py-unpack-tuple-and-ellipses-l399"></a>[`unpack_tuple_and_ellipses`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py#L399) (function)
- [ ] <a id="utils-py-getitem-returns-view-l417"></a>[`getitem_returns_view`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py#L417) (function)
- [ ] <a id="utils-py-check-array-indexer-l443"></a>[`check_array_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexers/utils.py#L443) (function) · [`pandas.api.indexers.check_array_indexer`](../reference/extensions.md#api-indexers-check-array-indexer)
