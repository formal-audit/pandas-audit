# `pandas.api.typing.TimeGrouper`

[All topics](../../README.md) · [Owner](../../modules/pandas.api.typing.md#api-typing-timegrouper) · [Object index](../README.md) · [Audit guide](../../guide.md)

Derive time bin edges from the anchor, offset and closure. Check output labels, empty bins and missing times.

[Properties and attributes](#section-properties-and-attributes) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-properties-and-attributes"></a>

## Properties and attributes

- [ ] <a id="api-typing-timegrouper-binner"></a>[`pandas.api.typing.TimeGrouper.binner`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/grouper.py#L292) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration.
- [ ] <a id="api-typing-timegrouper-closed"></a>[`pandas.api.typing.TimeGrouper.closed`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L2508) (observed) Test singleton intervals, included endpoints and large, signed or temporal bounds with exact arithmetic.
- [ ] <a id="api-typing-timegrouper-convention"></a>[`pandas.api.typing.TimeGrouper.convention`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L2510) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration.
- [ ] <a id="api-typing-timegrouper-dropna"></a>[`pandas.api.typing.TimeGrouper.dropna`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/grouper.py#L265) (observed) Count valid entries over the selected subset and compare threshold, axis and label retention rules.
- [ ] <a id="api-typing-timegrouper-fill-method"></a>[`pandas.api.typing.TimeGrouper.fill_method`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L2512) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration.
- [ ] <a id="api-typing-timegrouper-freq"></a>[`pandas.api.typing.TimeGrouper.freq`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/grouper.py#L287) (observed) Compare metadata with stored ticks, timezone and inferred spacing. Check slicing, gaps and missing values.
- [ ] <a id="api-typing-timegrouper-group-keys"></a>[`pandas.api.typing.TimeGrouper.group_keys`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L2514) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration.
- [ ] <a id="api-typing-timegrouper-how"></a>[`pandas.api.typing.TimeGrouper.how`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L2511) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration.
- [ ] <a id="api-typing-timegrouper-key"></a>[`pandas.api.typing.TimeGrouper.key`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/grouper.py#L285) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration.
- [ ] <a id="api-typing-timegrouper-label"></a>[`pandas.api.typing.TimeGrouper.label`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L2509) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration.
- [ ] <a id="api-typing-timegrouper-level"></a>[`pandas.api.typing.TimeGrouper.level`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/grouper.py#L286) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration.
- [ ] <a id="api-typing-timegrouper-limit"></a>[`pandas.api.typing.TimeGrouper.limit`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L2513) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration.
- [ ] <a id="api-typing-timegrouper-offset"></a>[`pandas.api.typing.TimeGrouper.offset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L2535) (observed) Reconstruct valid business days and intraday adjustments. Check duplicate holidays, weekend overlap and immutability.
- [ ] <a id="api-typing-timegrouper-origin"></a>[`pandas.api.typing.TimeGrouper.origin`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/resample.py#L2427) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration.
- [ ] <a id="api-typing-timegrouper-sort"></a>[`pandas.api.typing.TimeGrouper.sort`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/grouper.py#L264) (observed) Mark boundary rows by hand and compare bin membership, order, labels and empty bins with the effective resampling configuration.

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="api-typing-timegrouper-repr"></a>[`pandas.api.typing.TimeGrouper.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/groupby/grouper.py#L407) Check truncation, escaping, Unicode labels, missing values and the influence of display settings.
