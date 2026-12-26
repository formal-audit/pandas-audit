# DataFrame interchange

[All topics](../README.md) · [Index](README.md) · [Evidence](interchange.csv) · [Audit guide](../guide.md)

Check DataFrame, column and buffer objects together. A validity or offsets buffer may be absent. Capture the warning on the protocol entry point.

[Buffer methods](#section-buffer-methods) · [Categorical metadata](#section-categorical-metadata) · [Column buffers](#section-column-buffers) · [Columns](#section-columns)

<a id="section-buffer-methods"></a>

## Buffer methods

- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-data-0-dlpack"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['data'][0].__dlpack__` Check supported dtypes, copy restrictions, stream negotiation and producer lifetime. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L55)
- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-data-0-dlpack-device"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['data'][0].__dlpack_device__` Compare the reported device type and identifier with a consumer of the exported array. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L61)
- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-data-0-bufsize"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['data'][0].bufsize` Check byte length against physical element width, alignment, offsets and packed masks. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L42)
- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-data-0-ptr"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['data'][0].ptr` Inspect buffer identity and ownership through supported consumers, including empty arrays. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L49)
- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-offsets-0-dlpack"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['offsets'][0].__dlpack__` Check supported dtypes, copy restrictions, stream negotiation and producer lifetime. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L55)
- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-offsets-0-dlpack-device"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['offsets'][0].__dlpack_device__` Compare the reported device type and identifier with a consumer of the exported array. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L61)
- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-offsets-0-bufsize"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['offsets'][0].bufsize` Check byte length against physical element width, alignment, offsets and packed masks. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L42)
- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-offsets-0-ptr"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['offsets'][0].ptr` Inspect buffer identity and ownership through supported consumers, including empty arrays. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L49)
- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-validity-0-dlpack"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['validity'][0].__dlpack__` Check supported dtypes, copy restrictions, stream negotiation and producer lifetime. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L55)
- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-validity-0-dlpack-device"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['validity'][0].__dlpack_device__` Compare the reported device type and identifier with a consumer of the exported array. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L61)
- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-validity-0-bufsize"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['validity'][0].bufsize` Check byte length against physical element width, alignment, offsets and packed masks. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L42)
- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-validity-0-ptr"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['validity'][0].ptr` Inspect buffer identity and ownership through supported consumers, including empty arrays. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L49)

<a id="section-categorical-metadata"></a>

## Categorical metadata

- [ ] <a id="api-interchange-dataframe-get-column-describe-categorical-categories"></a>`pandas.api.interchange.DataFrame.get_column().describe_categorical['categories']` Reconstruct category labels from codes and the dictionary. Inspect ordering and missing codes.
- [ ] <a id="api-interchange-dataframe-get-column-describe-categorical-is-dictionary"></a>`pandas.api.interchange.DataFrame.get_column().describe_categorical['is_dictionary']` Reconstruct category labels from codes and the dictionary. Inspect ordering and missing codes.
- [ ] <a id="api-interchange-dataframe-get-column-describe-categorical-is-ordered"></a>`pandas.api.interchange.DataFrame.get_column().describe_categorical['is_ordered']` Reconstruct category labels from codes and the dictionary. Inspect ordering and missing codes.

<a id="section-column-buffers"></a>

## Column buffers

- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-data"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['data']` Check when the buffer can be absent. Compare dtype, alignment, byte order and length against the column metadata.
- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-offsets"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['offsets']` Check when the buffer can be absent. Compare dtype, alignment, byte order and length against the column metadata.
- [ ] <a id="api-interchange-dataframe-get-column-get-buffers-validity"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers()['validity']` Check when the buffer can be absent. Compare dtype, alignment, byte order and length against the column metadata.

<a id="section-columns"></a>

## Columns

- [ ] <a id="api-interchange-dataframe-get-column-describe-categorical"></a>`pandas.api.interchange.DataFrame.get_column().describe_categorical` Reconstruct category labels from codes and the dictionary. Inspect ordering and missing codes. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L184)
- [ ] <a id="api-interchange-dataframe-get-column-describe-null"></a>`pandas.api.interchange.DataFrame.get_column().describe_null` Compare the reported null convention with sentinel values or the validity mask. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L213)
- [ ] <a id="api-interchange-dataframe-get-column-dtype"></a>`pandas.api.interchange.DataFrame.get_column().dtype` Decode kind, bit width, format string and byte order. Check that the data buffer agrees. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L121)
- [ ] <a id="api-interchange-dataframe-get-column-get-buffers"></a>`pandas.api.interchange.DataFrame.get_column().get_buffers` Reconstruct a column from data, validity and offsets. Check null representation, offset units and lifetime. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L272)
- [ ] <a id="api-interchange-dataframe-get-column-get-chunks"></a>`pandas.api.interchange.DataFrame.get_column().get_chunks` Concatenate chunks in order. Check size constraints, copy permissions and schema consistency. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L255)
- [ ] <a id="api-interchange-dataframe-get-column-metadata"></a>`pandas.api.interchange.DataFrame.get_column().metadata` Check label and index metadata through slicing and round trips. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L243)
- [ ] <a id="api-interchange-dataframe-get-column-null-count"></a>`pandas.api.interchange.DataFrame.get_column().null_count` Count missing entries independently. Check nullable, empty and all-valid input. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L233)
- [ ] <a id="api-interchange-dataframe-get-column-num-chunks"></a>`pandas.api.interchange.DataFrame.get_column().num_chunks` Compare the declared chunk count with iteration and check empty partitions. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L249)
- [ ] <a id="api-interchange-dataframe-get-column-offset"></a>`pandas.api.interchange.DataFrame.get_column().offset` Trace the start of sliced data in its parent buffer. Distinguish element offsets from byte offsets. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L113)
- [ ] <a id="api-interchange-dataframe-get-column-size"></a>`pandas.api.interchange.DataFrame.get_column().size` Compare length with the row count after slicing and partitioning. [Source](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L106)
