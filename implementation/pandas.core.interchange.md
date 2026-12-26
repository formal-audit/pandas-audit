# `pandas.core.interchange`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/core/interchange/__init__.py](#section-pandas-core-interchange-init-py) · [pandas/core/interchange/buffer.py](#section-pandas-core-interchange-buffer-py) · [pandas/core/interchange/column.py](#section-pandas-core-interchange-column-py) · [pandas/core/interchange/dataframe.py](#section-pandas-core-interchange-dataframe-py) · [pandas/core/interchange/dataframe_protocol.py](#section-pandas-core-interchange-dataframe-protocol-py) · [pandas/core/interchange/from_dataframe.py](#section-pandas-core-interchange-from-dataframe-py) · [pandas/core/interchange/utils.py](#section-pandas-core-interchange-utils-py)

<a id="section-pandas-core-interchange-init-py"></a>

## `pandas/core/interchange/__init__.py`

<a id="file-pandas-core-interchange-init-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/__init__.py)


<a id="section-pandas-core-interchange-buffer-py"></a>

## `pandas/core/interchange/buffer.py`

<a id="file-pandas-core-interchange-buffer-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py)

- [ ] <a id="buffer-py-pandasbuffer-l18"></a>[`PandasBuffer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L18) (class)
- [ ] <a id="buffer-py-pandasbuffer-init-l23"></a>[`PandasBuffer.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L23) (method)
- [ ] <a id="buffer-py-pandasbuffer-bufsize-l42"></a>[`PandasBuffer.bufsize`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L42) (method)
- [ ] <a id="buffer-py-pandasbuffer-ptr-l49"></a>[`PandasBuffer.ptr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L49) (method)
- [ ] <a id="buffer-py-pandasbuffer-dlpack-l55"></a>[`PandasBuffer.__dlpack__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L55) (method)
- [ ] <a id="buffer-py-pandasbuffer-dlpack-device-l61"></a>[`PandasBuffer.__dlpack_device__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L61) (method)
- [ ] <a id="buffer-py-pandasbuffer-repr-l67"></a>[`PandasBuffer.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L67) (method)
- [ ] <a id="buffer-py-pandasbufferpyarrow-l81"></a>[`PandasBufferPyarrow`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L81) (class)
- [ ] <a id="buffer-py-pandasbufferpyarrow-init-l86"></a>[`PandasBufferPyarrow.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L86) (method)
- [ ] <a id="buffer-py-pandasbufferpyarrow-bufsize-l99"></a>[`PandasBufferPyarrow.bufsize`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L99) (method)
- [ ] <a id="buffer-py-pandasbufferpyarrow-ptr-l106"></a>[`PandasBufferPyarrow.ptr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L106) (method)
- [ ] <a id="buffer-py-pandasbufferpyarrow-dlpack-l112"></a>[`PandasBufferPyarrow.__dlpack__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L112) (method)
- [ ] <a id="buffer-py-pandasbufferpyarrow-dlpack-device-l118"></a>[`PandasBufferPyarrow.__dlpack_device__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L118) (method)
- [ ] <a id="buffer-py-pandasbufferpyarrow-repr-l124"></a>[`PandasBufferPyarrow.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/buffer.py#L124) (method)

<a id="section-pandas-core-interchange-column-py"></a>

## `pandas/core/interchange/column.py`

<a id="file-pandas-core-interchange-column-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py)

- [ ] <a id="column-py-pandascolumn-l74"></a>[`PandasColumn`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L74) (class)
- [ ] <a id="column-py-pandascolumn-init-l86"></a>[`PandasColumn.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L86) (method)
- [ ] <a id="column-py-pandascolumn-size-l106"></a>[`PandasColumn.size`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L106) (method)
- [ ] <a id="column-py-pandascolumn-offset-l113"></a>[`PandasColumn.offset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L113) (method)
- [ ] <a id="column-py-pandascolumn-dtype-l121"></a>[`PandasColumn.dtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L121) (method)
- [ ] <a id="column-py-pandascolumn-dtype-from-pandasdtype-l150"></a>[`PandasColumn._dtype_from_pandasdtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L150) (method)
- [ ] <a id="column-py-pandascolumn-describe-categorical-l184"></a>[`PandasColumn.describe_categorical`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L184) (method)
- [ ] <a id="column-py-pandascolumn-describe-null-l213"></a>[`PandasColumn.describe_null`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L213) (method)
- [ ] <a id="column-py-pandascolumn-null-count-l233"></a>[`PandasColumn.null_count`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L233) (method)
- [ ] <a id="column-py-pandascolumn-metadata-l243"></a>[`PandasColumn.metadata`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L243) (method)
- [ ] <a id="column-py-pandascolumn-num-chunks-l249"></a>[`PandasColumn.num_chunks`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L249) (method)
- [ ] <a id="column-py-pandascolumn-get-chunks-l255"></a>[`PandasColumn.get_chunks`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L255) (method)
- [ ] <a id="column-py-pandascolumn-get-buffers-l272"></a>[`PandasColumn.get_buffers`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L272) (method)
- [ ] <a id="column-py-pandascolumn-get-data-buffer-l309"></a>[`PandasColumn._get_data_buffer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L309) (method)
- [ ] <a id="column-py-pandascolumn-get-validity-buffer-l380"></a>[`PandasColumn._get_validity_buffer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L380) (method)
- [ ] <a id="column-py-pandascolumn-get-offsets-buffer-l437"></a>[`PandasColumn._get_offsets_buffer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/column.py#L437) (method)

<a id="section-pandas-core-interchange-dataframe-py"></a>

## `pandas/core/interchange/dataframe.py`

<a id="file-pandas-core-interchange-dataframe-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py)

- [ ] <a id="dataframe-py-pandasdataframexchg-l22"></a>[`PandasDataFrameXchg`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py#L22) (class)
- [ ] <a id="dataframe-py-pandasdataframexchg-init-l31"></a>[`PandasDataFrameXchg.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py#L31) (method)
- [ ] <a id="dataframe-py-pandasdataframexchg-dataframe-l43"></a>[`PandasDataFrameXchg.__dataframe__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py#L43) (method)
- [ ] <a id="dataframe-py-pandasdataframexchg-metadata-l51"></a>[`PandasDataFrameXchg.metadata`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py#L51) (method)
- [ ] <a id="dataframe-py-pandasdataframexchg-num-columns-l56"></a>[`PandasDataFrameXchg.num_columns`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py#L56) (method)
- [ ] <a id="dataframe-py-pandasdataframexchg-num-rows-l59"></a>[`PandasDataFrameXchg.num_rows`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py#L59) (method)
- [ ] <a id="dataframe-py-pandasdataframexchg-num-chunks-l62"></a>[`PandasDataFrameXchg.num_chunks`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py#L62) (method)
- [ ] <a id="dataframe-py-pandasdataframexchg-column-names-l65"></a>[`PandasDataFrameXchg.column_names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py#L65) (method)
- [ ] <a id="dataframe-py-pandasdataframexchg-get-column-l68"></a>[`PandasDataFrameXchg.get_column`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py#L68) (method)
- [ ] <a id="dataframe-py-pandasdataframexchg-get-column-by-name-l71"></a>[`PandasDataFrameXchg.get_column_by_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py#L71) (method)
- [ ] <a id="dataframe-py-pandasdataframexchg-get-columns-l74"></a>[`PandasDataFrameXchg.get_columns`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py#L74) (method)
- [ ] <a id="dataframe-py-pandasdataframexchg-select-columns-l80"></a>[`PandasDataFrameXchg.select_columns`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py#L80) (method)
- [ ] <a id="dataframe-py-pandasdataframexchg-select-columns-by-name-l90"></a>[`PandasDataFrameXchg.select_columns_by_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py#L90) (method)
- [ ] <a id="dataframe-py-pandasdataframexchg-get-chunks-l98"></a>[`PandasDataFrameXchg.get_chunks`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe.py#L98) (method)

<a id="section-pandas-core-interchange-dataframe-protocol-py"></a>

## `pandas/core/interchange/dataframe_protocol.py`

<a id="file-pandas-core-interchange-dataframe-protocol-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py)

- [ ] <a id="dataframe-protocol-py-dlpackdevicetype-l27"></a>[`DlpackDeviceType`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L27) (class)
- [ ] <a id="dataframe-protocol-py-dtypekind-l40"></a>[`DtypeKind`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L40) (class)
- [ ] <a id="dataframe-protocol-py-columnnulltype-l71"></a>[`ColumnNullType`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L71) (class)
- [ ] <a id="dataframe-protocol-py-columnbuffers-l96"></a>[`ColumnBuffers`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L96) (class)
- [ ] <a id="dataframe-protocol-py-categoricaldescription-l113"></a>[`CategoricalDescription`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L113) (class)
- [ ] <a id="dataframe-protocol-py-buffer-l123"></a>[`Buffer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L123) (class)
- [ ] <a id="dataframe-protocol-py-buffer-bufsize-l140"></a>[`Buffer.bufsize`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L140) (method)
- [ ] <a id="dataframe-protocol-py-buffer-ptr-l147"></a>[`Buffer.ptr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L147) (method)
- [ ] <a id="dataframe-protocol-py-buffer-dlpack-l153"></a>[`Buffer.__dlpack__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L153) (method)
- [ ] <a id="dataframe-protocol-py-buffer-dlpack-device-l168"></a>[`Buffer.__dlpack_device__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L168) (method)
- [ ] <a id="dataframe-protocol-py-column-l176"></a>[`Column`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L176) (class)
- [ ] <a id="dataframe-protocol-py-column-size-l221"></a>[`Column.size`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L221) (method)
- [ ] <a id="dataframe-protocol-py-column-offset-l231"></a>[`Column.offset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L231) (method)
- [ ] <a id="dataframe-protocol-py-column-dtype-l242"></a>[`Column.dtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L242) (method)
- [ ] <a id="dataframe-protocol-py-column-describe-categorical-l273"></a>[`Column.describe_categorical`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L273) (method)
- [ ] <a id="dataframe-protocol-py-column-describe-null-l295"></a>[`Column.describe_null`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L295) (method)
- [ ] <a id="dataframe-protocol-py-column-null-count-l307"></a>[`Column.null_count`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L307) (method)
- [ ] <a id="dataframe-protocol-py-column-metadata-l316"></a>[`Column.metadata`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L316) (method)
- [ ] <a id="dataframe-protocol-py-column-num-chunks-l322"></a>[`Column.num_chunks`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L322) (method)
- [ ] <a id="dataframe-protocol-py-column-get-chunks-l328"></a>[`Column.get_chunks`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L328) (method)
- [ ] <a id="dataframe-protocol-py-column-get-buffers-l336"></a>[`Column.get_buffers`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L336) (method)
- [ ] <a id="dataframe-protocol-py-dataframe-l368"></a>[`DataFrame`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L368) (class) · [`pandas.api.interchange.DataFrame`](../modules/pandas.api.interchange.md#api-interchange-dataframe)
- [ ] <a id="dataframe-protocol-py-dataframe-dataframe-l386"></a>[`DataFrame.__dataframe__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L386) (method) · [`pandas.api.interchange.DataFrame.__dataframe__`](../objects/api.interchange/DataFrame.md#api-interchange-dataframe-dataframe)
- [ ] <a id="dataframe-protocol-py-dataframe-metadata-l391"></a>[`DataFrame.metadata`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L391) (method) · [`pandas.api.interchange.DataFrame.metadata`](../objects/api.interchange/DataFrame.md#api-interchange-dataframe-metadata)
- [ ] <a id="dataframe-protocol-py-dataframe-num-columns-l403"></a>[`DataFrame.num_columns`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L403) (method) · [`pandas.api.interchange.DataFrame.num_columns`](../objects/api.interchange/DataFrame.md#api-interchange-dataframe-num-columns)
- [ ] <a id="dataframe-protocol-py-dataframe-num-rows-l409"></a>[`DataFrame.num_rows`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L409) (method) · [`pandas.api.interchange.DataFrame.num_rows`](../objects/api.interchange/DataFrame.md#api-interchange-dataframe-num-rows)
- [ ] <a id="dataframe-protocol-py-dataframe-num-chunks-l418"></a>[`DataFrame.num_chunks`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L418) (method) · [`pandas.api.interchange.DataFrame.num_chunks`](../objects/api.interchange/DataFrame.md#api-interchange-dataframe-num-chunks)
- [ ] <a id="dataframe-protocol-py-dataframe-column-names-l424"></a>[`DataFrame.column_names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L424) (method) · [`pandas.api.interchange.DataFrame.column_names`](../objects/api.interchange/DataFrame.md#api-interchange-dataframe-column-names)
- [ ] <a id="dataframe-protocol-py-dataframe-get-column-l430"></a>[`DataFrame.get_column`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L430) (method) · [`pandas.api.interchange.DataFrame.get_column`](../objects/api.interchange/DataFrame.md#api-interchange-dataframe-get-column)
- [ ] <a id="dataframe-protocol-py-dataframe-get-column-by-name-l436"></a>[`DataFrame.get_column_by_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L436) (method) · [`pandas.api.interchange.DataFrame.get_column_by_name`](../objects/api.interchange/DataFrame.md#api-interchange-dataframe-get-column-by-name)
- [ ] <a id="dataframe-protocol-py-dataframe-get-columns-l442"></a>[`DataFrame.get_columns`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L442) (method) · [`pandas.api.interchange.DataFrame.get_columns`](../objects/api.interchange/DataFrame.md#api-interchange-dataframe-get-columns)
- [ ] <a id="dataframe-protocol-py-dataframe-select-columns-l448"></a>[`DataFrame.select_columns`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L448) (method) · [`pandas.api.interchange.DataFrame.select_columns`](../objects/api.interchange/DataFrame.md#api-interchange-dataframe-select-columns)
- [ ] <a id="dataframe-protocol-py-dataframe-select-columns-by-name-l454"></a>[`DataFrame.select_columns_by_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L454) (method) · [`pandas.api.interchange.DataFrame.select_columns_by_name`](../objects/api.interchange/DataFrame.md#api-interchange-dataframe-select-columns-by-name)
- [ ] <a id="dataframe-protocol-py-dataframe-get-chunks-l460"></a>[`DataFrame.get_chunks`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/dataframe_protocol.py#L460) (method) · [`pandas.api.interchange.DataFrame.get_chunks`](../objects/api.interchange/DataFrame.md#api-interchange-dataframe-get-chunks)

<a id="section-pandas-core-interchange-from-dataframe-py"></a>

## `pandas/core/interchange/from_dataframe.py`

<a id="file-pandas-core-interchange-from-dataframe-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/from_dataframe.py)

- [ ] <a id="from-dataframe-py-from-dataframe-l42"></a>[`from_dataframe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/from_dataframe.py#L42) (function) · [`pandas.api.interchange.from_dataframe`](../reference/general_functions.md#api-interchange-from-dataframe)
- [ ] <a id="from-dataframe-py-from-dataframe-l142"></a>[`_from_dataframe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/from_dataframe.py#L142) (function)
- [ ] <a id="from-dataframe-py-protocol-df-chunk-to-pandas-l181"></a>[`protocol_df_chunk_to_pandas`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/from_dataframe.py#L181) (function)
- [ ] <a id="from-dataframe-py-primitive-column-to-ndarray-l225"></a>[`primitive_column_to_ndarray`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/from_dataframe.py#L225) (function)
- [ ] <a id="from-dataframe-py-categorical-column-to-series-l252"></a>[`categorical_column_to_series`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/from_dataframe.py#L252) (function)
- [ ] <a id="from-dataframe-py-string-column-to-ndarray-l304"></a>[`string_column_to_ndarray`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/from_dataframe.py#L304) (function)
- [ ] <a id="from-dataframe-py-parse-datetime-format-str-l399"></a>[`parse_datetime_format_str`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/from_dataframe.py#L399) (function)
- [ ] <a id="from-dataframe-py-datetime-column-to-ndarray-l432"></a>[`datetime_column_to_ndarray`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/from_dataframe.py#L432) (function)
- [ ] <a id="from-dataframe-py-buffer-to-ndarray-l469"></a>[`buffer_to_ndarray`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/from_dataframe.py#L469) (function)
- [ ] <a id="from-dataframe-py-set-nulls-l532"></a>[`set_nulls`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/from_dataframe.py#L532) (function)
- [ ] <a id="from-dataframe-py-set-nulls-l541"></a>[`set_nulls`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/from_dataframe.py#L541) (function)
- [ ] <a id="from-dataframe-py-set-nulls-l550"></a>[`set_nulls`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/from_dataframe.py#L550) (function)
- [ ] <a id="from-dataframe-py-set-nulls-l558"></a>[`set_nulls`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/from_dataframe.py#L558) (function)

<a id="section-pandas-core-interchange-utils-py"></a>

## `pandas/core/interchange/utils.py`

<a id="file-pandas-core-interchange-utils-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/utils.py)

- [ ] <a id="utils-py-arrowctypes-l61"></a>[`ArrowCTypes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/utils.py#L61) (class)
- [ ] <a id="utils-py-endianness-l95"></a>[`Endianness`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/utils.py#L95) (class)
- [ ] <a id="utils-py-dtype-to-arrow-c-fmt-l104"></a>[`dtype_to_arrow_c_fmt`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/utils.py#L104) (function)
- [ ] <a id="utils-py-maybe-rechunk-l160"></a>[`maybe_rechunk`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/interchange/utils.py#L160) (function)
