# `pandas.core.methods`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/core/methods/__init__.py](#section-pandas-core-methods-init-py) · [pandas/core/methods/describe.py](#section-pandas-core-methods-describe-py) · [pandas/core/methods/filter.py](#section-pandas-core-methods-filter-py) · [pandas/core/methods/select.py](#section-pandas-core-methods-select-py) · [pandas/core/methods/selectn.py](#section-pandas-core-methods-selectn-py) · [pandas/core/methods/to_dict.py](#section-pandas-core-methods-to-dict-py)

<a id="section-pandas-core-methods-init-py"></a>

## `pandas/core/methods/__init__.py`

<a id="file-pandas-core-methods-init-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/__init__.py)


<a id="section-pandas-core-methods-describe-py"></a>

## `pandas/core/methods/describe.py`

<a id="file-pandas-core-methods-describe-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py)

- [ ] <a id="describe-py-describe-ndframe-l59"></a>[`describe_ndframe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L59) (function)
- [ ] <a id="describe-py-ndframedescriberabstract-l114"></a>[`NDFrameDescriberAbstract`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L114) (class)
- [ ] <a id="describe-py-ndframedescriberabstract-init-l123"></a>[`NDFrameDescriberAbstract.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L123) (method)
- [ ] <a id="describe-py-ndframedescriberabstract-describe-l127"></a>[`NDFrameDescriberAbstract.describe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L127) (method)
- [ ] <a id="describe-py-seriesdescriber-l137"></a>[`SeriesDescriber`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L137) (class)
- [ ] <a id="describe-py-seriesdescriber-describe-l142"></a>[`SeriesDescriber.describe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L142) (method)
- [ ] <a id="describe-py-dataframedescriber-l149"></a>[`DataFrameDescriber`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L149) (class)
- [ ] <a id="describe-py-dataframedescriber-init-l164"></a>[`DataFrameDescriber.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L164) (method)
- [ ] <a id="describe-py-dataframedescriber-describe-l179"></a>[`DataFrameDescriber.describe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L179) (method)
- [ ] <a id="describe-py-dataframedescriber-select-data-l192"></a>[`DataFrameDescriber._select_data`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L192) (method)
- [ ] <a id="describe-py-reorder-columns-l217"></a>[`reorder_columns`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L217) (function)
- [ ] <a id="describe-py-describe-numeric-1d-l230"></a>[`describe_numeric_1d`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L230) (function)
- [ ] <a id="describe-py-describe-categorical-1d-l279"></a>[`describe_categorical_1d`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L279) (function)
- [ ] <a id="describe-py-describe-timestamp-1d-l311"></a>[`describe_timestamp_1d`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L311) (function)
- [ ] <a id="describe-py-select-describe-func-l337"></a>[`select_describe_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L337) (function)
- [ ] <a id="describe-py-refine-percentiles-l359"></a>[`_refine_percentiles`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/describe.py#L359) (function)

<a id="section-pandas-core-methods-filter-py"></a>

## `pandas/core/methods/filter.py`

<a id="file-pandas-core-methods-filter-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/filter.py)

- [ ] <a id="filter-py-is-mask-l40"></a>[`is_mask`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/filter.py#L40) (function)
- [ ] <a id="filter-py-filter-mask-l68"></a>[`filter_mask`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/filter.py#L68) (function)

<a id="section-pandas-core-methods-select-py"></a>

## `pandas/core/methods/select.py`

<a id="file-pandas-core-methods-select-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/select.py)

- [ ] <a id="select-py-parse-select-args-l29"></a>[`_parse_select_args`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/select.py#L29) (function)
- [ ] <a id="select-py-parse-select-args-is-sequence-l39"></a>[`_parse_select_args.is_sequence`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/select.py#L39) (nested)
- [ ] <a id="select-py-select-l60"></a>[`select`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/select.py#L60) (function)
- [ ] <a id="select-py-select-flush-labels-l80"></a>[`select.flush_labels`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/select.py#L80) (nested)
- [ ] <a id="select-py-select-set-column-l87"></a>[`select.set_column`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/select.py#L87) (nested)

<a id="section-pandas-core-methods-selectn-py"></a>

## `pandas/core/methods/selectn.py`

<a id="file-pandas-core-methods-selectn-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/selectn.py)

- [ ] <a id="selectn-py-selectn-l58"></a>[`SelectN`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/selectn.py#L58) (class)
- [ ] <a id="selectn-py-selectn-init-l59"></a>[`SelectN.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/selectn.py#L59) (method)
- [ ] <a id="selectn-py-selectn-compute-l69"></a>[`SelectN.compute`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/selectn.py#L69) (method)
- [ ] <a id="selectn-py-selectn-nlargest-l73"></a>[`SelectN.nlargest`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/selectn.py#L73) (method)
- [ ] <a id="selectn-py-selectn-nsmallest-l77"></a>[`SelectN.nsmallest`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/selectn.py#L77) (method)
- [ ] <a id="selectn-py-selectn-is-valid-dtype-n-method-l82"></a>[`SelectN.is_valid_dtype_n_method`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/selectn.py#L82) (method)
- [ ] <a id="selectn-py-selectnseries-l92"></a>[`SelectNSeries`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/selectn.py#L92) (class)
- [ ] <a id="selectn-py-selectnseries-compute-l107"></a>[`SelectNSeries.compute`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/selectn.py#L107) (method)
- [ ] <a id="selectn-py-selectnframe-l194"></a>[`SelectNFrame`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/selectn.py#L194) (class)
- [ ] <a id="selectn-py-selectnframe-init-l210"></a>[`SelectNFrame.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/selectn.py#L210) (method)
- [ ] <a id="selectn-py-selectnframe-compute-l225"></a>[`SelectNFrame.compute`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/selectn.py#L225) (method)
- [ ] <a id="selectn-py-selectnframe-compute-get-indexer-l238"></a>[`SelectNFrame.compute.get_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/selectn.py#L238) (nested)

<a id="section-pandas-core-methods-to-dict-py"></a>

## `pandas/core/methods/to_dict.py`

<a id="file-pandas-core-methods-to-dict-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/to_dict.py)

- [ ] <a id="to-dict-py-create-data-for-split-l38"></a>[`create_data_for_split`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/to_dict.py#L38) (function)
- [ ] <a id="to-dict-py-to-dict-l60"></a>[`to_dict`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/to_dict.py#L60) (function)
- [ ] <a id="to-dict-py-to-dict-l70"></a>[`to_dict`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/to_dict.py#L70) (function)
- [ ] <a id="to-dict-py-to-dict-l80"></a>[`to_dict`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/to_dict.py#L80) (function)
- [ ] <a id="to-dict-py-to-dict-l90"></a>[`to_dict`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/to_dict.py#L90) (function)
- [ ] <a id="to-dict-py-to-dict-l101"></a>[`to_dict`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/methods/to_dict.py#L101) (function)
