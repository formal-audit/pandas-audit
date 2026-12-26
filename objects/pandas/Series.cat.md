# `pandas.Series.cat`

[All topics](../../README.md) · [Owner](../../reference/series.md#series-cat) · [Object index](../README.md) · [Audit guide](../../guide.md)

Check accessor availability, category order, codes and missing values on categorical and ordinary inputs.

[Manual entries](#section-manual-entries) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.Series.cat.add_categories`](../../reference/series.md#series-cat-add-categories)
- [`pandas.Series.cat.as_ordered`](../../reference/series.md#series-cat-as-ordered)
- [`pandas.Series.cat.as_unordered`](../../reference/series.md#series-cat-as-unordered)
- [`pandas.Series.cat.categories`](../../reference/series.md#series-cat-categories)
- [`pandas.Series.cat.codes`](../../reference/series.md#series-cat-codes)
- [`pandas.Series.cat.ordered`](../../reference/series.md#series-cat-ordered)
- [`pandas.Series.cat.remove_categories`](../../reference/series.md#series-cat-remove-categories)
- [`pandas.Series.cat.remove_unused_categories`](../../reference/series.md#series-cat-remove-unused-categories)
- [`pandas.Series.cat.rename_categories`](../../reference/series.md#series-cat-rename-categories)
- [`pandas.Series.cat.reorder_categories`](../../reference/series.md#series-cat-reorder-categories)
- [`pandas.Series.cat.set_categories`](../../reference/series.md#series-cat-set-categories)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="series-cat-dir"></a>[`pandas.Series.cat.__dir__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/accessor.py#L49) Inspect label and attribute collisions, assignment behavior and invalidation of cached metadata. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/test_api.py#L59)
- [ ] <a id="series-cat-repr"></a>[`pandas.Series.cat.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L107) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_cat_accessor.py#L50)
- [ ] <a id="series-cat-setattr"></a>[`pandas.Series.cat.__setattr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L158) Inspect label and attribute collisions, assignment behavior and invalidation of cached metadata. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_cat_accessor.py#L50)
- [ ] <a id="series-cat-sizeof"></a>[`pandas.Series.cat.__sizeof__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L125) Compare memory reporting across empty and shared buffers, including deep object storage. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_cat_accessor.py#L50)
- [ ] <a id="series-cat-constructor"></a>[`pandas.Series.cat._constructor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/base.py#L101) Exercise a subclass across slicing and reshaping. Inspect the constructed type, metadata propagation and sharing. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/series/accessors/test_cat_accessor.py#L50)
