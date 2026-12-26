# `pandas.NamedAgg`

[All topics](../../README.md) · [Owner](../../reference/groupby.md#namedagg) · [Object index](../README.md) · [Audit guide](../../guide.md)

Match each output name to the selected column and operation. Check order, collisions and callable forwarding.

[Properties and attributes](#section-properties-and-attributes) · [Manual entries](#section-manual-entries) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="namedagg-aggfunc"></a>[`pandas.NamedAgg.aggfunc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/generic.py#L163) (observed) Resolve the input column and pass extra arguments to the aggregation. Check the output label and the sequence of callback inputs. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/aggregate/test_aggregate.py#L913)
- [ ] <a id="namedagg-column"></a>[`pandas.NamedAgg.column`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/generic.py#L162) (observed) Resolve the input column and pass extra arguments to the aggregation. Check the output label and the sequence of callback inputs. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/aggregate/test_aggregate.py#L913)
- [ ] <a id="namedagg-kwargs"></a>[`pandas.NamedAgg.kwargs`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/generic.py#L165) (observed) Resolve the input column and pass extra arguments to the aggregation. Check the output label and the sequence of callback inputs. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/aggregate/test_aggregate.py#L913)

<a id="section-manual-entries"></a>

## Manual entries

- [ ] <a id="namedagg-args"></a>[`pandas.NamedAgg.args`](https://pandas.pydata.org/pandas-docs/version/3.1/reference/api/pandas.NamedAgg.html#pandas.NamedAgg) Resolve the input column and pass extra arguments to the aggregation. Check the output label and the sequence of callback inputs. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/generic.py#L164) · [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/aggregate/test_aggregate.py#L913)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="namedagg-eq"></a>[`pandas.NamedAgg.__eq__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/generic.py#L109) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/aggregate/test_aggregate.py#L913)
- [ ] <a id="namedagg-getitem"></a>[`pandas.NamedAgg.__getitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/generic.py#L179) Check position and label semantics, slices, masks, repeated keys and the effect on any object sharing the data. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/aggregate/test_aggregate.py#L913)
- [ ] <a id="namedagg-hash"></a>[`pandas.NamedAgg.__hash__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/generic.py#L109) Check that hashing an instance raises TypeError. Compare membership in a set with the hashability of individual labels and values. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/aggregate/test_aggregate.py#L913)
- [ ] <a id="namedagg-match-args"></a>[`pandas.NamedAgg.__match_args__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/generic.py#L109) Exercise the hook through its caller. Check argument order, return type, ownership and fallback behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/aggregate/test_aggregate.py#L913)
- [ ] <a id="namedagg-replace"></a>[`pandas.NamedAgg.__replace__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/generic.py#L109) Exercise the hook through its caller. Check argument order, return type, ownership and fallback behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/aggregate/test_aggregate.py#L913)
- [ ] <a id="namedagg-repr"></a>[`pandas.NamedAgg.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/generic.py#L109) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/groupby/aggregate/test_aggregate.py#L913)
