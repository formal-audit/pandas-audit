# `pandas.io.sas`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/io/sas/__init__.py](#section-pandas-io-sas-init-py) · [pandas/io/sas/sas7bdat.py](#section-pandas-io-sas-sas7bdat-py) · [pandas/io/sas/sas_constants.py](#section-pandas-io-sas-sas-constants-py) · [pandas/io/sas/sas_xport.py](#section-pandas-io-sas-sas-xport-py) · [pandas/io/sas/sasreader.py](#section-pandas-io-sas-sasreader-py)

<a id="section-pandas-io-sas-init-py"></a>

## `pandas/io/sas/__init__.py`

<a id="file-pandas-io-sas-init-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/__init__.py)


<a id="section-pandas-io-sas-sas7bdat-py"></a>

## `pandas/io/sas/sas7bdat.py`

<a id="file-pandas-io-sas-sas7bdat-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py)

- [ ] <a id="sas7bdat-py-utf8-translation-table-l76"></a>[`_utf8_translation_table`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L76) (function)
- [ ] <a id="sas7bdat-py-sas-to-gregorian-correction-l163"></a>[`_sas_to_gregorian_correction`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L163) (function)
- [ ] <a id="sas7bdat-py-convert-datetimes-l180"></a>[`_convert_datetimes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L180) (function)
- [ ] <a id="sas7bdat-py-column-l236"></a>[`_Column`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L236) (class)
- [ ] <a id="sas7bdat-py-column-init-l244"></a>[`_Column.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L244) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-l263"></a>[`SAS7BDATReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L263) (class) · [`pandas.io.sas.sas7bdat.SAS7BDATReader`](../modules/pandas.io.sas.sas7bdat.md#io-sas-sas7bdat-sas7bdatreader) · [Other names](public.csv)
- [ ] <a id="sas7bdat-py-sas7bdatreader-init-l302"></a>[`SAS7BDATReader.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L302) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-metadata-signature-l362"></a>[`SAS7BDATReader._metadata_signature`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L362) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-validate-column-data-ranges-l383"></a>[`SAS7BDATReader._validate_column_data_ranges`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L383) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-column-data-lengths-l412"></a>[`SAS7BDATReader.column_data_lengths`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L412) (method) · [`pandas.io.sas.sas7bdat.SAS7BDATReader.column_data_lengths`](../objects/io.sas.sas7bdat/SAS7BDATReader.md#io-sas-sas7bdat-sas7bdatreader-column-data-lengths)
- [ ] <a id="sas7bdat-py-sas7bdatreader-column-data-offsets-l416"></a>[`SAS7BDATReader.column_data_offsets`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L416) (method) · [`pandas.io.sas.sas7bdat.SAS7BDATReader.column_data_offsets`](../objects/io.sas.sas7bdat/SAS7BDATReader.md#io-sas-sas7bdat-sas7bdatreader-column-data-offsets)
- [ ] <a id="sas7bdat-py-sas7bdatreader-column-types-l420"></a>[`SAS7BDATReader.column_types`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L420) (method) · [`pandas.io.sas.sas7bdat.SAS7BDATReader.column_types`](../objects/io.sas.sas7bdat/SAS7BDATReader.md#io-sas-sas7bdat-sas7bdatreader-column-types)
- [ ] <a id="sas7bdat-py-sas7bdatreader-close-l427"></a>[`SAS7BDATReader.close`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L427) (method) · [`pandas.io.sas.sas7bdat.SAS7BDATReader.close`](../objects/io.sas.sas7bdat/SAS7BDATReader.md#io-sas-sas7bdat-sas7bdatreader-close)
- [ ] <a id="sas7bdat-py-sas7bdatreader-get-properties-l430"></a>[`SAS7BDATReader._get_properties`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L430) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-next-l513"></a>[`SAS7BDATReader.__next__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L513) (method) · [`pandas.io.sas.sas7bdat.SAS7BDATReader.__next__`](../objects/io.sas.sas7bdat/SAS7BDATReader.md#io-sas-sas7bdat-sas7bdatreader-next)
- [ ] <a id="sas7bdat-py-sas7bdatreader-read-float-l521"></a>[`SAS7BDATReader._read_float`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L521) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-read-uint-l536"></a>[`SAS7BDATReader._read_uint`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L536) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-read-bytes-l556"></a>[`SAS7BDATReader._read_bytes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L556) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-parse-metadata-l563"></a>[`SAS7BDATReader._parse_metadata`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L563) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-process-page-meta-l602"></a>[`SAS7BDATReader._process_page_meta`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L602) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-read-page-header-l611"></a>[`SAS7BDATReader._read_page_header`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L611) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-process-page-metadata-l624"></a>[`SAS7BDATReader._process_page_metadata`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L624) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-process-rowsize-subheader-l634"></a>[`SAS7BDATReader._process_rowsize_subheader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L634) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-process-columnsize-subheader-l678"></a>[`SAS7BDATReader._process_columnsize_subheader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L678) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-process-subheader-counts-l689"></a>[`SAS7BDATReader._process_subheader_counts`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L689) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-process-columntext-subheader-l692"></a>[`SAS7BDATReader._process_columntext_subheader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L692) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-process-columnname-subheader-l737"></a>[`SAS7BDATReader._process_columnname_subheader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L737) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-process-columnattributes-subheader-l770"></a>[`SAS7BDATReader._process_columnattributes_subheader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L770) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-process-columnlist-subheader-l796"></a>[`SAS7BDATReader._process_columnlist_subheader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L796) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-process-format-subheader-l800"></a>[`SAS7BDATReader._process_format_subheader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L800) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-read-l870"></a>[`SAS7BDATReader.read`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L870) (method) · [`pandas.io.sas.sas7bdat.SAS7BDATReader.read`](../objects/io.sas.sas7bdat/SAS7BDATReader.md#io-sas-sas7bdat-sas7bdatreader-read)
- [ ] <a id="sas7bdat-py-sas7bdatreader-string-mode-l928"></a>[`SAS7BDATReader._string_mode`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L928) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-setup-string-buffers-l961"></a>[`SAS7BDATReader._setup_string_buffers`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L961) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-read-page-data-l988"></a>[`SAS7BDATReader._read_page_data`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L988) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-read-next-page-l1003"></a>[`SAS7BDATReader._read_next_page`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L1003) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-chunk-to-dataframe-l1021"></a>[`SAS7BDATReader._chunk_to_dataframe`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L1021) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-string-column-l1061"></a>[`SAS7BDATReader._string_column`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L1061) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-decode-string-l1114"></a>[`SAS7BDATReader._decode_string`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L1114) (method)
- [ ] <a id="sas7bdat-py-sas7bdatreader-convert-header-text-l1117"></a>[`SAS7BDATReader._convert_header_text`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas7bdat.py#L1117) (method)

<a id="section-pandas-io-sas-sas-constants-py"></a>

## `pandas/io/sas/sas_constants.py`

<a id="file-pandas-io-sas-sas-constants-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_constants.py)

- [ ] <a id="sas-constants-py-sasindex-l216"></a>[`SASIndex`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_constants.py#L216) (class)

<a id="section-pandas-io-sas-sas-xport-py"></a>

## `pandas/io/sas/sas_xport.py`

<a id="file-pandas-io-sas-sas-xport-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py)

- [ ] <a id="sas-xport-py-parse-date-l132"></a>[`_parse_date`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L132) (function)
- [ ] <a id="sas-xport-py-split-line-l141"></a>[`_split_line`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L141) (function)
- [ ] <a id="sas-xport-py-handle-truncated-float-vec-l163"></a>[`_handle_truncated_float_vec`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L163) (function)
- [ ] <a id="sas-xport-py-parse-float-vec-l182"></a>[`_parse_float_vec`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L182) (function)
- [ ] <a id="sas-xport-py-xportreader-l239"></a>[`XportReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L239) (class) · [`pandas.io.sas.sas_xport.XportReader`](../modules/pandas.io.sas.sas_xport.md#io-sas-sas-xport-xportreader) · [Other names](public.csv)
- [ ] <a id="sas-xport-py-xportreader-init-l244"></a>[`XportReader.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L244) (method)
- [ ] <a id="sas-xport-py-xportreader-close-l281"></a>[`XportReader.close`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L281) (method) · [`pandas.io.sas.sas_xport.XportReader.close`](../objects/io.sas.sas_xport/XportReader.md#io-sas-sas-xport-xportreader-close)
- [ ] <a id="sas-xport-py-xportreader-get-row-l284"></a>[`XportReader._get_row`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L284) (method)
- [ ] <a id="sas-xport-py-xportreader-read-header-l287"></a>[`XportReader._read_header`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L287) (method)
- [ ] <a id="sas-xport-py-xportreader-next-l410"></a>[`XportReader.__next__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L410) (method) · [`pandas.io.sas.sas_xport.XportReader.__next__`](../objects/io.sas.sas_xport/XportReader.md#io-sas-sas-xport-xportreader-next)
- [ ] <a id="sas-xport-py-xportreader-record-count-l413"></a>[`XportReader._record_count`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L413) (method)
- [ ] <a id="sas-xport-py-xportreader-get-chunk-l451"></a>[`XportReader.get_chunk`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L451) (method) · [`pandas.api.typing.SASReader.get_chunk`](../objects/api.typing/SASReader.md#api-typing-sasreader-get-chunk) · [Other names](public.csv)
- [ ] <a id="sas-xport-py-xportreader-missing-double-l468"></a>[`XportReader._missing_double`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L468) (method)
- [ ] <a id="sas-xport-py-xportreader-read-l479"></a>[`XportReader.read`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sas_xport.py#L479) (method) · [`pandas.io.sas.sas_xport.XportReader.read`](../objects/io.sas.sas_xport/XportReader.md#io-sas-sas-xport-xportreader-read)

<a id="section-pandas-io-sas-sasreader-py"></a>

## `pandas/io/sas/sasreader.py`

<a id="file-pandas-io-sas-sasreader-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py)

- [ ] <a id="sasreader-py-sasreader-l37"></a>[`SASReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L37) (class) · [`pandas.api.typing.SASReader`](../modules/pandas.api.typing.md#api-typing-sasreader) · [Other names](public.csv)
- [ ] <a id="sasreader-py-sasreader-read-l43"></a>[`SASReader.read`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L43) (method) · [`pandas.api.typing.SASReader.read`](../objects/api.typing/SASReader.md#api-typing-sasreader-read)
- [ ] <a id="sasreader-py-sasreader-close-l46"></a>[`SASReader.close`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L46) (method) · [`pandas.api.typing.SASReader.close`](../objects/api.typing/SASReader.md#api-typing-sasreader-close)
- [ ] <a id="sasreader-py-sasreader-enter-l48"></a>[`SASReader.__enter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L48) (method) · [`pandas.api.typing.SASReader.__enter__`](../objects/api.typing/SASReader.md#api-typing-sasreader-enter) · [Other names](public.csv)
- [ ] <a id="sasreader-py-sasreader-exit-l51"></a>[`SASReader.__exit__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L51) (method) · [`pandas.api.typing.SASReader.__exit__`](../objects/api.typing/SASReader.md#api-typing-sasreader-exit) · [Other names](public.csv)
- [ ] <a id="sasreader-py-read-sas-l61"></a>[`read_sas`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L61) (function)
- [ ] <a id="sasreader-py-read-sas-l74"></a>[`read_sas`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L74) (function)
- [ ] <a id="sasreader-py-read-sas-l87"></a>[`read_sas`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/io/sas/sasreader.py#L87) (function) · [`pandas.read_sas`](../reference/io.md#read-sas) · [Other names](public.csv)
