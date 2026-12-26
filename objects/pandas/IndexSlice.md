# `pandas.IndexSlice`

[All topics](../../README.md) · [Owner](../../reference/indexing.md#indexslice) · [Object index](../README.md) · [Audit guide](../../guide.md)

Compare the constructed key with explicit slices and tuples, including open bounds, steps and missing labels.

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="indexslice-getitem"></a>[`pandas.IndexSlice.__getitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/indexing.py#L183) Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/indexing/test_xs.py#L323)
