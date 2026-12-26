# `pandas.Flags`

[All topics](../../README.md) · [Owner](../../reference/series.md#flags) · [Object index](../README.md) · [Audit guide](../../guide.md)

Test duplicate-label enforcement on both axes and propagation through copies and joins.

[Manual entries](#section-manual-entries) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-manual-entries"></a>

## Manual entries

- [ ] <a id="flags-allows-duplicate-labels"></a>[`pandas.Flags.allows_duplicate_labels`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.Flags.html#pandas.Flags) Apply a duplicate-producing operation before and after setting the flag. Check propagation, error detail and whether the source changed. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/flags.py#L68) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/frame/test_api.py#L376)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="flags-eq"></a>[`pandas.Flags.__eq__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/flags.py#L126) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation.
- [ ] <a id="flags-getitem"></a>[`pandas.Flags.__getitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/flags.py#L112) Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data.
- [ ] <a id="flags-hash"></a>[`pandas.Flags.__hash__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/flags.py#L13) Check that hashing an instance raises TypeError. Compare membership in a set with the hashability of individual labels and values.
- [ ] <a id="flags-repr"></a>[`pandas.Flags.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/flags.py#L123) Check truncation, escaping, Unicode labels, missing values and the influence of display settings.
- [ ] <a id="flags-setitem"></a>[`pandas.Flags.__setitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/flags.py#L118) Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data. [Choices](../../interfaces/modes/members.series.md#flags-setitem-value-false)
