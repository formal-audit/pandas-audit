# Parameter choices for Input/output

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[DataFrame.to_clipboard](#section-pandas-dataframe-to-clipboard) · [DataFrame.to_csv](#section-pandas-dataframe-to-csv) · [DataFrame.to_excel](#section-pandas-dataframe-to-excel) · [DataFrame.to_html](#section-pandas-dataframe-to-html) · [DataFrame.to_iceberg](#section-pandas-dataframe-to-iceberg) · [DataFrame.to_json](#section-pandas-dataframe-to-json) · [DataFrame.to_latex](#section-pandas-dataframe-to-latex) · [DataFrame.to_orc](#section-pandas-dataframe-to-orc) · [DataFrame.to_parquet](#section-pandas-dataframe-to-parquet) · [DataFrame.to_pickle](#section-pandas-dataframe-to-pickle) · [DataFrame.to_sql](#section-pandas-dataframe-to-sql) · [DataFrame.to_stata](#section-pandas-dataframe-to-stata) · [DataFrame.to_xml](#section-pandas-dataframe-to-xml) · [ExcelFile](#section-pandas-excelfile) · [ExcelFile.parse](#section-pandas-excelfile-parse) · [ExcelWriter](#section-pandas-excelwriter) · [HDFStore.append](#section-pandas-hdfstore-append) · [HDFStore.append_to_multiple](#section-pandas-hdfstore-append-to-multiple) · [HDFStore.copy](#section-pandas-hdfstore-copy) · [HDFStore.flush](#section-pandas-hdfstore-flush) · [HDFStore.put](#section-pandas-hdfstore-put) · [HDFStore.select](#section-pandas-hdfstore-select) · [HDFStore.select_as_multiple](#section-pandas-hdfstore-select-as-multiple) · [api.typing.JsonReader](#section-pandas-api-typing-jsonreader) · [io.formats.style.Styler.to_excel](#section-pandas-io-formats-style-styler-to-excel) · [io.formats.style.Styler.to_html](#section-pandas-io-formats-style-styler-to-html) · [io.formats.style.Styler.to_latex](#section-pandas-io-formats-style-styler-to-latex) · [io.json.build_table_schema](#section-pandas-io-json-build-table-schema) · [io.parsers.TextFileReader](#section-pandas-io-parsers-textfilereader) · [json_normalize](#section-pandas-json-normalize) · [read_clipboard](#section-pandas-read-clipboard) · [read_csv](#section-pandas-read-csv) · [read_excel](#section-pandas-read-excel) · [read_feather](#section-pandas-read-feather) · [read_fwf](#section-pandas-read-fwf) · [read_hdf](#section-pandas-read-hdf) · [read_html](#section-pandas-read-html) · [read_iceberg](#section-pandas-read-iceberg) · [read_json](#section-pandas-read-json) · [read_orc](#section-pandas-read-orc) · [read_parquet](#section-pandas-read-parquet) · [read_pickle](#section-pandas-read-pickle) · [read_sas](#section-pandas-read-sas) · [read_spss](#section-pandas-read-spss) · [read_sql](#section-pandas-read-sql) · [read_sql_query](#section-pandas-read-sql-query) · [read_sql_table](#section-pandas-read-sql-table) · [read_stata](#section-pandas-read-stata) · [read_table](#section-pandas-read-table) · [read_xml](#section-pandas-read-xml)

<a id="section-pandas-dataframe-to-clipboard"></a>

## [`pandas.DataFrame.to_clipboard`](../../reference/io.md#dataframe-to-clipboard)

- [ ] <a id="dataframe-to-clipboard-excel-false"></a>`pandas.DataFrame.to_clipboard(excel=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-to-clipboard-excel-true"></a>`pandas.DataFrame.to_clipboard(excel=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-to-csv"></a>

## [`pandas.DataFrame.to_csv`](../../reference/io.md#dataframe-to-csv)

- [ ] <a id="dataframe-to-csv-compression-bz2"></a>`pandas.DataFrame.to_csv(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-csv-compression-gzip"></a>`pandas.DataFrame.to_csv(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-csv-compression-infer"></a>`pandas.DataFrame.to_csv(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-csv-compression-tar"></a>`pandas.DataFrame.to_csv(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-csv-compression-xz"></a>`pandas.DataFrame.to_csv(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-csv-compression-zip"></a>`pandas.DataFrame.to_csv(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-csv-compression-zstd"></a>`pandas.DataFrame.to_csv(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-csv-doublequote-false"></a>`pandas.DataFrame.to_csv(doublequote=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-csv-doublequote-true"></a>`pandas.DataFrame.to_csv(doublequote=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-csv-errors-backslashreplace"></a>`pandas.DataFrame.to_csv(errors='backslashreplace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="dataframe-to-csv-errors-ignore"></a>`pandas.DataFrame.to_csv(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="dataframe-to-csv-errors-namereplace"></a>`pandas.DataFrame.to_csv(errors='namereplace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="dataframe-to-csv-errors-replace"></a>`pandas.DataFrame.to_csv(errors='replace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="dataframe-to-csv-errors-strict"></a>`pandas.DataFrame.to_csv(errors='strict')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="dataframe-to-csv-errors-surrogateescape"></a>`pandas.DataFrame.to_csv(errors='surrogateescape')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="dataframe-to-csv-errors-xmlcharrefreplace"></a>`pandas.DataFrame.to_csv(errors='xmlcharrefreplace')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration
- [ ] <a id="dataframe-to-csv-header-false"></a>`pandas.DataFrame.to_csv(header=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-csv-header-true"></a>`pandas.DataFrame.to_csv(header=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-csv-index-false"></a>`pandas.DataFrame.to_csv(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-csv-index-true"></a>`pandas.DataFrame.to_csv(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-csv-mode-a"></a>`pandas.DataFrame.to_csv(mode='a')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list
- [ ] <a id="dataframe-to-csv-mode-w"></a>`pandas.DataFrame.to_csv(mode='w')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list
- [ ] <a id="dataframe-to-csv-mode-x"></a>`pandas.DataFrame.to_csv(mode='x')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list

<a id="section-pandas-dataframe-to-excel"></a>

## [`pandas.DataFrame.to_excel`](../../reference/io.md#dataframe-to-excel)

- [ ] <a id="dataframe-to-excel-autofilter-false"></a>`pandas.DataFrame.to_excel(autofilter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-to-excel-autofilter-true"></a>`pandas.DataFrame.to_excel(autofilter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-to-excel-engine-odf"></a>`pandas.DataFrame.to_excel(engine='odf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry
- [ ] <a id="dataframe-to-excel-engine-openpyxl"></a>`pandas.DataFrame.to_excel(engine='openpyxl')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry, annotation
- [ ] <a id="dataframe-to-excel-engine-xlsxwriter"></a>`pandas.DataFrame.to_excel(engine='xlsxwriter')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry, annotation
- [ ] <a id="dataframe-to-excel-engine-none"></a>`pandas.DataFrame.to_excel(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="dataframe-to-excel-header-false"></a>`pandas.DataFrame.to_excel(header=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="dataframe-to-excel-header-true"></a>`pandas.DataFrame.to_excel(header=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="dataframe-to-excel-index-false"></a>`pandas.DataFrame.to_excel(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="dataframe-to-excel-index-true"></a>`pandas.DataFrame.to_excel(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="dataframe-to-excel-merge-cells-columns"></a>`pandas.DataFrame.to_excel(merge_cells='columns')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="dataframe-to-excel-merge-cells-false"></a>`pandas.DataFrame.to_excel(merge_cells=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-to-excel-merge-cells-true"></a>`pandas.DataFrame.to_excel(merge_cells=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-to-html"></a>

## [`pandas.DataFrame.to_html`](../../reference/io.md#dataframe-to-html)

- [ ] <a id="dataframe-to-html-bold-rows-false"></a>`pandas.DataFrame.to_html(bold_rows=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-bold-rows-true"></a>`pandas.DataFrame.to_html(bold_rows=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-border-false"></a>`pandas.DataFrame.to_html(border=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration
- [ ] <a id="dataframe-to-html-border-none"></a>`pandas.DataFrame.to_html(border=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-html-border-true"></a>`pandas.DataFrame.to_html(border=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration
- [ ] <a id="dataframe-to-html-escape-false"></a>`pandas.DataFrame.to_html(escape=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-escape-true"></a>`pandas.DataFrame.to_html(escape=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-header-false"></a>`pandas.DataFrame.to_html(header=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-header-true"></a>`pandas.DataFrame.to_html(header=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-index-false"></a>`pandas.DataFrame.to_html(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-index-true"></a>`pandas.DataFrame.to_html(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-index-names-false"></a>`pandas.DataFrame.to_html(index_names=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-index-names-true"></a>`pandas.DataFrame.to_html(index_names=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-notebook-false"></a>`pandas.DataFrame.to_html(notebook=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-notebook-true"></a>`pandas.DataFrame.to_html(notebook=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-render-links-false"></a>`pandas.DataFrame.to_html(render_links=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-render-links-true"></a>`pandas.DataFrame.to_html(render_links=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-show-dimensions-false"></a>`pandas.DataFrame.to_html(show_dimensions=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-show-dimensions-true"></a>`pandas.DataFrame.to_html(show_dimensions=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-html-sparsify-false"></a>`pandas.DataFrame.to_html(sparsify=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="dataframe-to-html-sparsify-none"></a>`pandas.DataFrame.to_html(sparsify=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-html-sparsify-true"></a>`pandas.DataFrame.to_html(sparsify=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual

<a id="section-pandas-dataframe-to-iceberg"></a>

## [`pandas.DataFrame.to_iceberg`](../../reference/io.md#dataframe-to-iceberg)

- [ ] <a id="dataframe-to-iceberg-append-false"></a>`pandas.DataFrame.to_iceberg(append=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-to-iceberg-append-true"></a>`pandas.DataFrame.to_iceberg(append=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-to-json"></a>

## [`pandas.DataFrame.to_json`](../../reference/io.md#dataframe-to-json)

- [ ] <a id="dataframe-to-json-compression-bz2"></a>`pandas.DataFrame.to_json(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-json-compression-gzip"></a>`pandas.DataFrame.to_json(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-json-compression-infer"></a>`pandas.DataFrame.to_json(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-json-compression-tar"></a>`pandas.DataFrame.to_json(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-json-compression-xz"></a>`pandas.DataFrame.to_json(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-json-compression-zip"></a>`pandas.DataFrame.to_json(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-json-compression-zstd"></a>`pandas.DataFrame.to_json(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-json-date-format-epoch"></a>`pandas.DataFrame.to_json(date_format='epoch')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="dataframe-to-json-date-format-iso"></a>`pandas.DataFrame.to_json(date_format='iso')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="dataframe-to-json-date-format-none"></a>`pandas.DataFrame.to_json(date_format=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-to-json-date-unit-ms"></a>`pandas.DataFrame.to_json(date_unit='ms')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-json-date-unit-ns"></a>`pandas.DataFrame.to_json(date_unit='ns')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-json-date-unit-s"></a>`pandas.DataFrame.to_json(date_unit='s')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-json-date-unit-us"></a>`pandas.DataFrame.to_json(date_unit='us')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-json-force-ascii-false"></a>`pandas.DataFrame.to_json(force_ascii=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-to-json-force-ascii-true"></a>`pandas.DataFrame.to_json(force_ascii=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-to-json-index-false"></a>`pandas.DataFrame.to_json(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, manual
- [ ] <a id="dataframe-to-json-index-none"></a>`pandas.DataFrame.to_json(index=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="dataframe-to-json-index-true"></a>`pandas.DataFrame.to_json(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, manual
- [ ] <a id="dataframe-to-json-lines-false"></a>`pandas.DataFrame.to_json(lines=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-to-json-lines-true"></a>`pandas.DataFrame.to_json(lines=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-to-json-mode-a"></a>`pandas.DataFrame.to_json(mode='a')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-json-mode-w"></a>`pandas.DataFrame.to_json(mode='w')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-json-orient-columns"></a>`pandas.DataFrame.to_json(orient='columns')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation
- [ ] <a id="dataframe-to-json-orient-index"></a>`pandas.DataFrame.to_json(orient='index')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation
- [ ] <a id="dataframe-to-json-orient-records"></a>`pandas.DataFrame.to_json(orient='records')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation
- [ ] <a id="dataframe-to-json-orient-split"></a>`pandas.DataFrame.to_json(orient='split')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation
- [ ] <a id="dataframe-to-json-orient-table"></a>`pandas.DataFrame.to_json(orient='table')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation
- [ ] <a id="dataframe-to-json-orient-values"></a>`pandas.DataFrame.to_json(orient='values')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation
- [ ] <a id="dataframe-to-json-orient-none"></a>`pandas.DataFrame.to_json(orient=None)` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation

<a id="section-pandas-dataframe-to-latex"></a>

## [`pandas.DataFrame.to_latex`](../../reference/io.md#dataframe-to-latex)

- [ ] <a id="dataframe-to-latex-bold-rows-false"></a>`pandas.DataFrame.to_latex(bold_rows=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-latex-bold-rows-true"></a>`pandas.DataFrame.to_latex(bold_rows=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-latex-escape-false"></a>`pandas.DataFrame.to_latex(escape=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="dataframe-to-latex-escape-none"></a>`pandas.DataFrame.to_latex(escape=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-latex-escape-true"></a>`pandas.DataFrame.to_latex(escape=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="dataframe-to-latex-header-false"></a>`pandas.DataFrame.to_latex(header=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-latex-header-true"></a>`pandas.DataFrame.to_latex(header=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-latex-index-false"></a>`pandas.DataFrame.to_latex(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-latex-index-true"></a>`pandas.DataFrame.to_latex(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-latex-index-names-false"></a>`pandas.DataFrame.to_latex(index_names=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-latex-index-names-true"></a>`pandas.DataFrame.to_latex(index_names=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-latex-longtable-false"></a>`pandas.DataFrame.to_latex(longtable=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="dataframe-to-latex-longtable-none"></a>`pandas.DataFrame.to_latex(longtable=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-latex-longtable-true"></a>`pandas.DataFrame.to_latex(longtable=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="dataframe-to-latex-multicolumn-false"></a>`pandas.DataFrame.to_latex(multicolumn=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="dataframe-to-latex-multicolumn-none"></a>`pandas.DataFrame.to_latex(multicolumn=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-latex-multicolumn-true"></a>`pandas.DataFrame.to_latex(multicolumn=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="dataframe-to-latex-multirow-false"></a>`pandas.DataFrame.to_latex(multirow=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="dataframe-to-latex-multirow-none"></a>`pandas.DataFrame.to_latex(multirow=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-latex-multirow-true"></a>`pandas.DataFrame.to_latex(multirow=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="dataframe-to-latex-sparsify-false"></a>`pandas.DataFrame.to_latex(sparsify=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="dataframe-to-latex-sparsify-none"></a>`pandas.DataFrame.to_latex(sparsify=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-latex-sparsify-true"></a>`pandas.DataFrame.to_latex(sparsify=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual

<a id="section-pandas-dataframe-to-orc"></a>

## [`pandas.DataFrame.to_orc`](../../reference/io.md#dataframe-to-orc)

- [ ] <a id="dataframe-to-orc-engine-pyarrow"></a>`pandas.DataFrame.to_orc(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration, manual
- [ ] <a id="dataframe-to-orc-index-false"></a>`pandas.DataFrame.to_orc(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, declaration, manual
- [ ] <a id="dataframe-to-orc-index-none"></a>`pandas.DataFrame.to_orc(index=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="dataframe-to-orc-index-true"></a>`pandas.DataFrame.to_orc(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, declaration, manual

<a id="section-pandas-dataframe-to-parquet"></a>

## [`pandas.DataFrame.to_parquet`](../../reference/io.md#dataframe-to-parquet)

- [ ] <a id="dataframe-to-parquet-compression-brotli"></a>`pandas.DataFrame.to_parquet(compression='brotli')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-parquet-compression-gzip"></a>`pandas.DataFrame.to_parquet(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-parquet-compression-lz4"></a>`pandas.DataFrame.to_parquet(compression='lz4')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-parquet-compression-snappy"></a>`pandas.DataFrame.to_parquet(compression='snappy')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-parquet-compression-zstd"></a>`pandas.DataFrame.to_parquet(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-parquet-engine-auto"></a>`pandas.DataFrame.to_parquet(engine='auto')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration, manual
- [ ] <a id="dataframe-to-parquet-engine-fastparquet"></a>`pandas.DataFrame.to_parquet(engine='fastparquet')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration, manual
- [ ] <a id="dataframe-to-parquet-engine-pyarrow"></a>`pandas.DataFrame.to_parquet(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration, manual
- [ ] <a id="dataframe-to-parquet-index-false"></a>`pandas.DataFrame.to_parquet(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, declaration, manual
- [ ] <a id="dataframe-to-parquet-index-none"></a>`pandas.DataFrame.to_parquet(index=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="dataframe-to-parquet-index-true"></a>`pandas.DataFrame.to_parquet(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, declaration, manual

<a id="section-pandas-dataframe-to-pickle"></a>

## [`pandas.DataFrame.to_pickle`](../../reference/io.md#dataframe-to-pickle)

- [ ] <a id="dataframe-to-pickle-compression-bz2"></a>`pandas.DataFrame.to_pickle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-pickle-compression-gzip"></a>`pandas.DataFrame.to_pickle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-pickle-compression-infer"></a>`pandas.DataFrame.to_pickle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-pickle-compression-tar"></a>`pandas.DataFrame.to_pickle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-pickle-compression-xz"></a>`pandas.DataFrame.to_pickle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-pickle-compression-zip"></a>`pandas.DataFrame.to_pickle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-pickle-compression-zstd"></a>`pandas.DataFrame.to_pickle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation

<a id="section-pandas-dataframe-to-sql"></a>

## [`pandas.DataFrame.to_sql`](../../reference/io.md#dataframe-to-sql)

- [ ] <a id="dataframe-to-sql-if-exists-append"></a>`pandas.DataFrame.to_sql(if_exists='append')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-to-sql-if-exists-delete-rows"></a>`pandas.DataFrame.to_sql(if_exists='delete_rows')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-to-sql-if-exists-fail"></a>`pandas.DataFrame.to_sql(if_exists='fail')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-to-sql-if-exists-replace"></a>`pandas.DataFrame.to_sql(if_exists='replace')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="dataframe-to-sql-index-false"></a>`pandas.DataFrame.to_sql(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="dataframe-to-sql-index-true"></a>`pandas.DataFrame.to_sql(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="dataframe-to-sql-method-multi"></a>`pandas.DataFrame.to_sql(method='multi')` Use an isolated transaction. Check identifier quoting, type mapping, index columns, conflict handling and rollback. annotation, manual, manual list
- [ ] <a id="dataframe-to-sql-method-none"></a>`pandas.DataFrame.to_sql(method=None)` Use an isolated transaction. Check identifier quoting, type mapping, index columns, conflict handling and rollback. annotation, manual

<a id="section-pandas-dataframe-to-stata"></a>

## [`pandas.DataFrame.to_stata`](../../reference/io.md#dataframe-to-stata)

- [ ] <a id="dataframe-to-stata-byteorder"></a>`pandas.DataFrame.to_stata(byteorder='<')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-stata-byteorder-2"></a>`pandas.DataFrame.to_stata(byteorder='>')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-stata-byteorder-big"></a>`pandas.DataFrame.to_stata(byteorder='big')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-stata-byteorder-little"></a>`pandas.DataFrame.to_stata(byteorder='little')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-stata-byteorder-none"></a>`pandas.DataFrame.to_stata(byteorder=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="dataframe-to-stata-compression-bz2"></a>`pandas.DataFrame.to_stata(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-stata-compression-gzip"></a>`pandas.DataFrame.to_stata(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-stata-compression-infer"></a>`pandas.DataFrame.to_stata(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-stata-compression-tar"></a>`pandas.DataFrame.to_stata(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-stata-compression-xz"></a>`pandas.DataFrame.to_stata(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-stata-compression-zip"></a>`pandas.DataFrame.to_stata(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-stata-compression-zstd"></a>`pandas.DataFrame.to_stata(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="dataframe-to-stata-version-114"></a>`pandas.DataFrame.to_stata(version=114)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="dataframe-to-stata-version-117"></a>`pandas.DataFrame.to_stata(version=117)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="dataframe-to-stata-version-118"></a>`pandas.DataFrame.to_stata(version=118)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="dataframe-to-stata-version-119"></a>`pandas.DataFrame.to_stata(version=119)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="dataframe-to-stata-version-none"></a>`pandas.DataFrame.to_stata(version=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="dataframe-to-stata-write-index-false"></a>`pandas.DataFrame.to_stata(write_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="dataframe-to-stata-write-index-true"></a>`pandas.DataFrame.to_stata(write_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-dataframe-to-xml"></a>

## [`pandas.DataFrame.to_xml`](../../reference/io.md#dataframe-to-xml)

- [ ] <a id="dataframe-to-xml-compression-bz2"></a>`pandas.DataFrame.to_xml(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-xml-compression-gzip"></a>`pandas.DataFrame.to_xml(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-xml-compression-infer"></a>`pandas.DataFrame.to_xml(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-xml-compression-tar"></a>`pandas.DataFrame.to_xml(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-xml-compression-xz"></a>`pandas.DataFrame.to_xml(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-xml-compression-zip"></a>`pandas.DataFrame.to_xml(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-xml-compression-zstd"></a>`pandas.DataFrame.to_xml(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="dataframe-to-xml-index-false"></a>`pandas.DataFrame.to_xml(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-xml-index-true"></a>`pandas.DataFrame.to_xml(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-xml-parser-etree"></a>`pandas.DataFrame.to_xml(parser='etree')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="dataframe-to-xml-parser-lxml"></a>`pandas.DataFrame.to_xml(parser='lxml')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="dataframe-to-xml-pretty-print-false"></a>`pandas.DataFrame.to_xml(pretty_print=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-xml-pretty-print-true"></a>`pandas.DataFrame.to_xml(pretty_print=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-xml-xml-declaration-false"></a>`pandas.DataFrame.to_xml(xml_declaration=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="dataframe-to-xml-xml-declaration-true"></a>`pandas.DataFrame.to_xml(xml_declaration=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual

<a id="section-pandas-excelfile"></a>

## [`pandas.ExcelFile`](../../reference/io.md#excelfile)

- [ ] <a id="excelfile-engine-calamine"></a>`pandas.ExcelFile(engine='calamine')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry
- [ ] <a id="excelfile-engine-odf"></a>`pandas.ExcelFile(engine='odf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry
- [ ] <a id="excelfile-engine-openpyxl"></a>`pandas.ExcelFile(engine='openpyxl')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry
- [ ] <a id="excelfile-engine-pyxlsb"></a>`pandas.ExcelFile(engine='pyxlsb')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry
- [ ] <a id="excelfile-engine-xlrd"></a>`pandas.ExcelFile(engine='xlrd')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry
- [ ] <a id="excelfile-engine-none"></a>`pandas.ExcelFile(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation

<a id="section-pandas-excelfile-parse"></a>

## [`pandas.ExcelFile.parse`](../../reference/io.md#excelfile-parse)

- [ ] <a id="excelfile-parse-dtype-backend-numpy-nullable"></a>`pandas.ExcelFile.parse(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="excelfile-parse-dtype-backend-pyarrow"></a>`pandas.ExcelFile.parse(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="excelfile-parse-parse-dates-false"></a>`pandas.ExcelFile.parse(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, manual
- [ ] <a id="excelfile-parse-parse-dates-true"></a>`pandas.ExcelFile.parse(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, manual

<a id="section-pandas-excelwriter"></a>

## [`pandas.ExcelWriter`](../../reference/io.md#excelwriter)

- [ ] <a id="excelwriter-engine-odf"></a>`pandas.ExcelWriter(engine='odf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry, docstring, manual
- [ ] <a id="excelwriter-engine-openpyxl"></a>`pandas.ExcelWriter(engine='openpyxl')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry, docstring, manual
- [ ] <a id="excelwriter-engine-xlsxwriter"></a>`pandas.ExcelWriter(engine='xlsxwriter')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry, docstring, manual
- [ ] <a id="excelwriter-engine-none"></a>`pandas.ExcelWriter(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="excelwriter-if-sheet-exists-error"></a>`pandas.ExcelWriter(if_sheet_exists='error')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="excelwriter-if-sheet-exists-new"></a>`pandas.ExcelWriter(if_sheet_exists='new')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="excelwriter-if-sheet-exists-overlay"></a>`pandas.ExcelWriter(if_sheet_exists='overlay')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="excelwriter-if-sheet-exists-replace"></a>`pandas.ExcelWriter(if_sheet_exists='replace')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="excelwriter-if-sheet-exists-none"></a>`pandas.ExcelWriter(if_sheet_exists=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="excelwriter-mode-a"></a>`pandas.ExcelWriter(mode='a')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="excelwriter-mode-w"></a>`pandas.ExcelWriter(mode='w')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual

<a id="section-pandas-hdfstore-append"></a>

## [`pandas.HDFStore.append`](../../reference/io.md#hdfstore-append)

- [ ] <a id="hdfstore-append-append-false"></a>`pandas.HDFStore.append(append=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="hdfstore-append-append-true"></a>`pandas.HDFStore.append(append=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="hdfstore-append-complib-blosc"></a>`pandas.HDFStore.append(complib='blosc')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="hdfstore-append-complib-bzip2"></a>`pandas.HDFStore.append(complib='bzip2')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="hdfstore-append-complib-lzo"></a>`pandas.HDFStore.append(complib='lzo')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="hdfstore-append-complib-zlib"></a>`pandas.HDFStore.append(complib='zlib')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="hdfstore-append-data-columns-none"></a>`pandas.HDFStore.append(data_columns=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="hdfstore-append-data-columns-true"></a>`pandas.HDFStore.append(data_columns=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="hdfstore-append-dropna-false"></a>`pandas.HDFStore.append(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, manual
- [ ] <a id="hdfstore-append-dropna-true"></a>`pandas.HDFStore.append(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, manual
- [ ] <a id="hdfstore-append-format-table"></a>`pandas.HDFStore.append(format='table')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list
- [ ] <a id="hdfstore-append-index-false"></a>`pandas.HDFStore.append(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="hdfstore-append-index-true"></a>`pandas.HDFStore.append(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual

<a id="section-pandas-hdfstore-append-to-multiple"></a>

## [`pandas.HDFStore.append_to_multiple`](../../reference/io.md#hdfstore-append-to-multiple)

- [ ] <a id="hdfstore-append-to-multiple-dropna-false"></a>`pandas.HDFStore.append_to_multiple(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, manual
- [ ] <a id="hdfstore-append-to-multiple-dropna-true"></a>`pandas.HDFStore.append_to_multiple(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, manual

<a id="section-pandas-hdfstore-copy"></a>

## [`pandas.HDFStore.copy`](../../reference/io.md#hdfstore-copy)

- [ ] <a id="hdfstore-copy-fletcher32-false"></a>`pandas.HDFStore.copy(fletcher32=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="hdfstore-copy-fletcher32-true"></a>`pandas.HDFStore.copy(fletcher32=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="hdfstore-copy-overwrite-false"></a>`pandas.HDFStore.copy(overwrite=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="hdfstore-copy-overwrite-true"></a>`pandas.HDFStore.copy(overwrite=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="hdfstore-copy-propindexes-false"></a>`pandas.HDFStore.copy(propindexes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="hdfstore-copy-propindexes-true"></a>`pandas.HDFStore.copy(propindexes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-hdfstore-flush"></a>

## [`pandas.HDFStore.flush`](../../reference/io.md#hdfstore-flush)

- [ ] <a id="hdfstore-flush-fsync-false"></a>`pandas.HDFStore.flush(fsync=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="hdfstore-flush-fsync-true"></a>`pandas.HDFStore.flush(fsync=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-hdfstore-put"></a>

## [`pandas.HDFStore.put`](../../reference/io.md#hdfstore-put)

- [ ] <a id="hdfstore-put-append-false"></a>`pandas.HDFStore.put(append=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="hdfstore-put-append-true"></a>`pandas.HDFStore.put(append=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="hdfstore-put-complib-blosc"></a>`pandas.HDFStore.put(complib='blosc')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="hdfstore-put-complib-bzip2"></a>`pandas.HDFStore.put(complib='bzip2')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="hdfstore-put-complib-lzo"></a>`pandas.HDFStore.put(complib='lzo')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="hdfstore-put-complib-zlib"></a>`pandas.HDFStore.put(complib='zlib')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="hdfstore-put-data-columns-none"></a>`pandas.HDFStore.put(data_columns=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="hdfstore-put-data-columns-true"></a>`pandas.HDFStore.put(data_columns=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="hdfstore-put-dropna-false"></a>`pandas.HDFStore.put(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, manual
- [ ] <a id="hdfstore-put-dropna-true"></a>`pandas.HDFStore.put(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, manual
- [ ] <a id="hdfstore-put-format-fixed"></a>`pandas.HDFStore.put(format='fixed')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="hdfstore-put-format-table"></a>`pandas.HDFStore.put(format='table')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="hdfstore-put-index-false"></a>`pandas.HDFStore.put(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="hdfstore-put-index-true"></a>`pandas.HDFStore.put(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="hdfstore-put-track-times-false"></a>`pandas.HDFStore.put(track_times=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="hdfstore-put-track-times-true"></a>`pandas.HDFStore.put(track_times=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual

<a id="section-pandas-hdfstore-select"></a>

## [`pandas.HDFStore.select`](../../reference/io.md#hdfstore-select)

- [ ] <a id="hdfstore-select-auto-close-false"></a>`pandas.HDFStore.select(auto_close=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="hdfstore-select-auto-close-true"></a>`pandas.HDFStore.select(auto_close=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="hdfstore-select-iterator-false"></a>`pandas.HDFStore.select(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, manual
- [ ] <a id="hdfstore-select-iterator-true"></a>`pandas.HDFStore.select(iterator=True)` Check the result type and the return on omission. Apply the predicate to an in-memory copy and compare row coordinates, order, projected fields and missing entries. [`pandas.io.pytables.TableIterator`](../../modules/pandas.io.pytables.md#io-pytables-tableiterator) · annotation, boolean default, manual

<a id="section-pandas-hdfstore-select-as-multiple"></a>

## [`pandas.HDFStore.select_as_multiple`](../../reference/io.md#hdfstore-select-as-multiple)

- [ ] <a id="hdfstore-select-as-multiple-auto-close-false"></a>`pandas.HDFStore.select_as_multiple(auto_close=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="hdfstore-select-as-multiple-auto-close-true"></a>`pandas.HDFStore.select_as_multiple(auto_close=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="hdfstore-select-as-multiple-iterator-false"></a>`pandas.HDFStore.select_as_multiple(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, manual
- [ ] <a id="hdfstore-select-as-multiple-iterator-true"></a>`pandas.HDFStore.select_as_multiple(iterator=True)` Check the result type and the return on omission. Apply the predicate to an in-memory copy and compare row coordinates, order, projected fields and missing entries. [`pandas.io.pytables.TableIterator`](../../modules/pandas.io.pytables.md#io-pytables-tableiterator) · annotation, boolean default, manual

<a id="section-pandas-api-typing-jsonreader"></a>

## [`pandas.api.typing.JsonReader`](../../reference/io.md#api-typing-jsonreader)

- [ ] <a id="api-typing-jsonreader-compression-bz2"></a>`pandas.api.typing.JsonReader(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="api-typing-jsonreader-compression-gzip"></a>`pandas.api.typing.JsonReader(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="api-typing-jsonreader-compression-infer"></a>`pandas.api.typing.JsonReader(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="api-typing-jsonreader-compression-tar"></a>`pandas.api.typing.JsonReader(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="api-typing-jsonreader-compression-xz"></a>`pandas.api.typing.JsonReader(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="api-typing-jsonreader-compression-zip"></a>`pandas.api.typing.JsonReader(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="api-typing-jsonreader-compression-zstd"></a>`pandas.api.typing.JsonReader(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="api-typing-jsonreader-convert-axes-false"></a>`pandas.api.typing.JsonReader(convert_axes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-jsonreader-convert-axes-true"></a>`pandas.api.typing.JsonReader(convert_axes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-jsonreader-convert-dates-false"></a>`pandas.api.typing.JsonReader(convert_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="api-typing-jsonreader-convert-dates-true"></a>`pandas.api.typing.JsonReader(convert_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="api-typing-jsonreader-dtype-false"></a>`pandas.api.typing.JsonReader(dtype=False)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. docstring, manual
- [ ] <a id="api-typing-jsonreader-dtype-true"></a>`pandas.api.typing.JsonReader(dtype=True)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. docstring, manual
- [ ] <a id="api-typing-jsonreader-dtype-backend-numpy-nullable"></a>`pandas.api.typing.JsonReader(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual
- [ ] <a id="api-typing-jsonreader-dtype-backend-pyarrow"></a>`pandas.api.typing.JsonReader(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual
- [ ] <a id="api-typing-jsonreader-engine-pyarrow"></a>`pandas.api.typing.JsonReader(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual
- [ ] <a id="api-typing-jsonreader-engine-ujson"></a>`pandas.api.typing.JsonReader(engine='ujson')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual
- [ ] <a id="api-typing-jsonreader-keep-default-dates-false"></a>`pandas.api.typing.JsonReader(keep_default_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-jsonreader-keep-default-dates-true"></a>`pandas.api.typing.JsonReader(keep_default_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-jsonreader-lines-false"></a>`pandas.api.typing.JsonReader(lines=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-jsonreader-lines-true"></a>`pandas.api.typing.JsonReader(lines=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-jsonreader-precise-float-false"></a>`pandas.api.typing.JsonReader(precise_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-jsonreader-precise-float-true"></a>`pandas.api.typing.JsonReader(precise_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="api-typing-jsonreader-typ-frame"></a>`pandas.api.typing.JsonReader(typ='frame')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="api-typing-jsonreader-typ-series"></a>`pandas.api.typing.JsonReader(typ='series')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual

<a id="section-pandas-io-formats-style-styler-to-excel"></a>

## [`pandas.io.formats.style.Styler.to_excel`](../../reference/io.md#io-formats-style-styler-to-excel)

- [ ] <a id="io-formats-style-styler-to-excel-autofilter-false"></a>`pandas.io.formats.style.Styler.to_excel(autofilter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="io-formats-style-styler-to-excel-autofilter-true"></a>`pandas.io.formats.style.Styler.to_excel(autofilter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="io-formats-style-styler-to-excel-header-false"></a>`pandas.io.formats.style.Styler.to_excel(header=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="io-formats-style-styler-to-excel-header-true"></a>`pandas.io.formats.style.Styler.to_excel(header=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="io-formats-style-styler-to-excel-index-false"></a>`pandas.io.formats.style.Styler.to_excel(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="io-formats-style-styler-to-excel-index-true"></a>`pandas.io.formats.style.Styler.to_excel(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="io-formats-style-styler-to-excel-merge-cells-columns"></a>`pandas.io.formats.style.Styler.to_excel(merge_cells='columns')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="io-formats-style-styler-to-excel-merge-cells-false"></a>`pandas.io.formats.style.Styler.to_excel(merge_cells=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="io-formats-style-styler-to-excel-merge-cells-true"></a>`pandas.io.formats.style.Styler.to_excel(merge_cells=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="io-formats-style-styler-to-excel-verbose-false"></a>`pandas.io.formats.style.Styler.to_excel(verbose=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="io-formats-style-styler-to-excel-verbose-true"></a>`pandas.io.formats.style.Styler.to_excel(verbose=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-io-formats-style-styler-to-html"></a>

## [`pandas.io.formats.style.Styler.to_html`](../../reference/io.md#io-formats-style-styler-to-html)

- [ ] <a id="io-formats-style-styler-to-html-bold-headers-false"></a>`pandas.io.formats.style.Styler.to_html(bold_headers=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="io-formats-style-styler-to-html-bold-headers-true"></a>`pandas.io.formats.style.Styler.to_html(bold_headers=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="io-formats-style-styler-to-html-doctype-html-false"></a>`pandas.io.formats.style.Styler.to_html(doctype_html=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="io-formats-style-styler-to-html-doctype-html-true"></a>`pandas.io.formats.style.Styler.to_html(doctype_html=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="io-formats-style-styler-to-html-exclude-styles-false"></a>`pandas.io.formats.style.Styler.to_html(exclude_styles=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="io-formats-style-styler-to-html-exclude-styles-true"></a>`pandas.io.formats.style.Styler.to_html(exclude_styles=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="io-formats-style-styler-to-html-sparse-columns-false"></a>`pandas.io.formats.style.Styler.to_html(sparse_columns=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="io-formats-style-styler-to-html-sparse-columns-none"></a>`pandas.io.formats.style.Styler.to_html(sparse_columns=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-style-styler-to-html-sparse-columns-true"></a>`pandas.io.formats.style.Styler.to_html(sparse_columns=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="io-formats-style-styler-to-html-sparse-index-false"></a>`pandas.io.formats.style.Styler.to_html(sparse_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="io-formats-style-styler-to-html-sparse-index-none"></a>`pandas.io.formats.style.Styler.to_html(sparse_index=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-style-styler-to-html-sparse-index-true"></a>`pandas.io.formats.style.Styler.to_html(sparse_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual

<a id="section-pandas-io-formats-style-styler-to-latex"></a>

## [`pandas.io.formats.style.Styler.to_latex`](../../reference/io.md#io-formats-style-styler-to-latex)

- [ ] <a id="io-formats-style-styler-to-latex-convert-css-false"></a>`pandas.io.formats.style.Styler.to_latex(convert_css=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="io-formats-style-styler-to-latex-convert-css-true"></a>`pandas.io.formats.style.Styler.to_latex(convert_css=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="io-formats-style-styler-to-latex-hrules-false"></a>`pandas.io.formats.style.Styler.to_latex(hrules=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="io-formats-style-styler-to-latex-hrules-none"></a>`pandas.io.formats.style.Styler.to_latex(hrules=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-style-styler-to-latex-hrules-true"></a>`pandas.io.formats.style.Styler.to_latex(hrules=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="io-formats-style-styler-to-latex-multicol-align-c"></a>`pandas.io.formats.style.Styler.to_latex(multicol_align='c')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="io-formats-style-styler-to-latex-multicol-align-l"></a>`pandas.io.formats.style.Styler.to_latex(multicol_align='l')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="io-formats-style-styler-to-latex-multicol-align-naive-l"></a>`pandas.io.formats.style.Styler.to_latex(multicol_align='naive-l')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="io-formats-style-styler-to-latex-multicol-align-naive-r"></a>`pandas.io.formats.style.Styler.to_latex(multicol_align='naive-r')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="io-formats-style-styler-to-latex-multicol-align-r"></a>`pandas.io.formats.style.Styler.to_latex(multicol_align='r')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="io-formats-style-styler-to-latex-multicol-align-none"></a>`pandas.io.formats.style.Styler.to_latex(multicol_align=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-style-styler-to-latex-multirow-align-b"></a>`pandas.io.formats.style.Styler.to_latex(multirow_align='b')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="io-formats-style-styler-to-latex-multirow-align-c"></a>`pandas.io.formats.style.Styler.to_latex(multirow_align='c')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="io-formats-style-styler-to-latex-multirow-align-naive"></a>`pandas.io.formats.style.Styler.to_latex(multirow_align='naive')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="io-formats-style-styler-to-latex-multirow-align-t"></a>`pandas.io.formats.style.Styler.to_latex(multirow_align='t')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="io-formats-style-styler-to-latex-multirow-align-none"></a>`pandas.io.formats.style.Styler.to_latex(multirow_align=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-style-styler-to-latex-position-float-centering"></a>`pandas.io.formats.style.Styler.to_latex(position_float='centering')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="io-formats-style-styler-to-latex-position-float-raggedleft"></a>`pandas.io.formats.style.Styler.to_latex(position_float='raggedleft')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="io-formats-style-styler-to-latex-position-float-raggedright"></a>`pandas.io.formats.style.Styler.to_latex(position_float='raggedright')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="io-formats-style-styler-to-latex-position-float-none"></a>`pandas.io.formats.style.Styler.to_latex(position_float=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-style-styler-to-latex-siunitx-false"></a>`pandas.io.formats.style.Styler.to_latex(siunitx=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="io-formats-style-styler-to-latex-siunitx-true"></a>`pandas.io.formats.style.Styler.to_latex(siunitx=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="io-formats-style-styler-to-latex-sparse-columns-false"></a>`pandas.io.formats.style.Styler.to_latex(sparse_columns=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="io-formats-style-styler-to-latex-sparse-columns-none"></a>`pandas.io.formats.style.Styler.to_latex(sparse_columns=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-style-styler-to-latex-sparse-columns-true"></a>`pandas.io.formats.style.Styler.to_latex(sparse_columns=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="io-formats-style-styler-to-latex-sparse-index-false"></a>`pandas.io.formats.style.Styler.to_latex(sparse_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="io-formats-style-styler-to-latex-sparse-index-none"></a>`pandas.io.formats.style.Styler.to_latex(sparse_index=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-formats-style-styler-to-latex-sparse-index-true"></a>`pandas.io.formats.style.Styler.to_latex(sparse_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual

<a id="section-pandas-io-json-build-table-schema"></a>

## [`pandas.io.json.build_table_schema`](../../reference/io.md#io-json-build-table-schema)

- [ ] <a id="io-json-build-table-schema-index-false"></a>`pandas.io.json.build_table_schema(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="io-json-build-table-schema-index-true"></a>`pandas.io.json.build_table_schema(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="io-json-build-table-schema-primary-key-false"></a>`pandas.io.json.build_table_schema(primary_key=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="io-json-build-table-schema-primary-key-none"></a>`pandas.io.json.build_table_schema(primary_key=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="io-json-build-table-schema-primary-key-true"></a>`pandas.io.json.build_table_schema(primary_key=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="io-json-build-table-schema-version-false"></a>`pandas.io.json.build_table_schema(version=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="io-json-build-table-schema-version-true"></a>`pandas.io.json.build_table_schema(version=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-io-parsers-textfilereader"></a>

## [`pandas.io.parsers.TextFileReader`](../../reference/io.md#io-parsers-textfilereader)

- [ ] <a id="io-parsers-textfilereader-engine-c"></a>`pandas.io.parsers.TextFileReader(engine='c')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual
- [ ] <a id="io-parsers-textfilereader-engine-pyarrow"></a>`pandas.io.parsers.TextFileReader(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual
- [ ] <a id="io-parsers-textfilereader-engine-python"></a>`pandas.io.parsers.TextFileReader(engine='python')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual
- [ ] <a id="io-parsers-textfilereader-engine-python-fwf"></a>`pandas.io.parsers.TextFileReader(engine='python-fwf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual
- [ ] <a id="io-parsers-textfilereader-engine-none"></a>`pandas.io.parsers.TextFileReader(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation

<a id="section-pandas-json-normalize"></a>

## [`pandas.json_normalize`](../../reference/io.md#json-normalize)

- [ ] <a id="json-normalize-errors-ignore"></a>`pandas.json_normalize(errors='ignore')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, manual, manual list
- [ ] <a id="json-normalize-errors-raise"></a>`pandas.json_normalize(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, manual, manual list

<a id="section-pandas-read-clipboard"></a>

## [`pandas.read_clipboard`](../../reference/io.md#read-clipboard)

- [ ] <a id="read-clipboard-dtype-backend-numpy-nullable"></a>`pandas.read_clipboard(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="read-clipboard-dtype-backend-pyarrow"></a>`pandas.read_clipboard(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list

<a id="section-pandas-read-csv"></a>

## [`pandas.read_csv`](../../reference/io.md#read-csv)

- [ ] <a id="read-csv-cache-dates-false"></a>`pandas.read_csv(cache_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-cache-dates-true"></a>`pandas.read_csv(cache_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-compression-bz2"></a>`pandas.read_csv(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-csv-compression-gzip"></a>`pandas.read_csv(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-csv-compression-infer"></a>`pandas.read_csv(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-csv-compression-tar"></a>`pandas.read_csv(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-csv-compression-xz"></a>`pandas.read_csv(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-csv-compression-zip"></a>`pandas.read_csv(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-csv-compression-zstd"></a>`pandas.read_csv(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-csv-date-format-iso8601"></a>`pandas.read_csv(date_format='ISO8601')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="read-csv-date-format-mixed"></a>`pandas.read_csv(date_format='mixed')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="read-csv-date-format-none"></a>`pandas.read_csv(date_format=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="read-csv-dayfirst-false"></a>`pandas.read_csv(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, manual
- [ ] <a id="read-csv-dayfirst-true"></a>`pandas.read_csv(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, manual
- [ ] <a id="read-csv-doublequote-false"></a>`pandas.read_csv(doublequote=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-doublequote-true"></a>`pandas.read_csv(doublequote=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-dtype-backend-numpy-nullable"></a>`pandas.read_csv(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list · [Trials](../trials.csv)
- [ ] <a id="read-csv-dtype-backend-pyarrow"></a>`pandas.read_csv(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list · [Trials](../trials.csv)
- [ ] <a id="read-csv-engine-c"></a>`pandas.read_csv(engine='c')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual · [Trials](../trials.csv)
- [ ] <a id="read-csv-engine-pyarrow"></a>`pandas.read_csv(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual · [Trials](../trials.csv)
- [ ] <a id="read-csv-engine-python"></a>`pandas.read_csv(engine='python')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual · [Trials](../trials.csv)
- [ ] <a id="read-csv-engine-python-fwf"></a>`pandas.read_csv(engine='python-fwf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation · [Trials](../trials.csv)
- [ ] <a id="read-csv-engine-none"></a>`pandas.read_csv(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation · [Trials](../trials.csv)
- [ ] <a id="read-csv-float-precision-high"></a>`pandas.read_csv(float_precision='high')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-csv-float-precision-legacy"></a>`pandas.read_csv(float_precision='legacy')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-csv-float-precision-round-trip"></a>`pandas.read_csv(float_precision='round_trip')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-csv-float-precision-none"></a>`pandas.read_csv(float_precision=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="read-csv-header-infer"></a>`pandas.read_csv(header='infer')` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, manual, manual list
- [ ] <a id="read-csv-index-col-false"></a>`pandas.read_csv(index_col=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="read-csv-index-col-none"></a>`pandas.read_csv(index_col=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="read-csv-iterator-false"></a>`pandas.read_csv(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration, manual
- [ ] <a id="read-csv-iterator-true"></a>`pandas.read_csv(iterator=True)` Check the result type and the return on omission. Vary quoting, delimiters, embedded newlines and missing tokens. Compare engines and concatenate chunks before checking values, dtypes and row numbers. [`pandas.io.parsers.TextFileReader`](../../reference/io.md#io-parsers-textfilereader) · annotation, boolean default, declaration, manual
- [ ] <a id="read-csv-keep-default-na-false"></a>`pandas.read_csv(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-keep-default-na-true"></a>`pandas.read_csv(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-low-memory-false"></a>`pandas.read_csv(low_memory=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-low-memory-true"></a>`pandas.read_csv(low_memory=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-memory-map-false"></a>`pandas.read_csv(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-memory-map-true"></a>`pandas.read_csv(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-na-filter-false"></a>`pandas.read_csv(na_filter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-na-filter-true"></a>`pandas.read_csv(na_filter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-on-bad-lines-error"></a>`pandas.read_csv(on_bad_lines='error')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list
- [ ] <a id="read-csv-on-bad-lines-skip"></a>`pandas.read_csv(on_bad_lines='skip')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list
- [ ] <a id="read-csv-on-bad-lines-warn"></a>`pandas.read_csv(on_bad_lines='warn')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list
- [ ] <a id="read-csv-parse-dates-false"></a>`pandas.read_csv(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, manual
- [ ] <a id="read-csv-parse-dates-none"></a>`pandas.read_csv(parse_dates=None)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="read-csv-parse-dates-true"></a>`pandas.read_csv(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, manual
- [ ] <a id="read-csv-quoting-0"></a>`pandas.read_csv(quoting=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="read-csv-quoting-1"></a>`pandas.read_csv(quoting=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="read-csv-quoting-2"></a>`pandas.read_csv(quoting=2)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="read-csv-quoting-3"></a>`pandas.read_csv(quoting=3)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="read-csv-skip-blank-lines-false"></a>`pandas.read_csv(skip_blank_lines=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-skip-blank-lines-true"></a>`pandas.read_csv(skip_blank_lines=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-skipinitialspace-false"></a>`pandas.read_csv(skipinitialspace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-csv-skipinitialspace-true"></a>`pandas.read_csv(skipinitialspace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-read-excel"></a>

## [`pandas.read_excel`](../../reference/io.md#read-excel)

- [ ] <a id="read-excel-dtype-backend-numpy-nullable"></a>`pandas.read_excel(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration, manual, manual list
- [ ] <a id="read-excel-dtype-backend-pyarrow"></a>`pandas.read_excel(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration, manual, manual list
- [ ] <a id="read-excel-engine-calamine"></a>`pandas.read_excel(engine='calamine')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry, annotation, declaration, manual
- [ ] <a id="read-excel-engine-odf"></a>`pandas.read_excel(engine='odf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry, annotation, declaration, manual
- [ ] <a id="read-excel-engine-openpyxl"></a>`pandas.read_excel(engine='openpyxl')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry, annotation, declaration, manual
- [ ] <a id="read-excel-engine-pyxlsb"></a>`pandas.read_excel(engine='pyxlsb')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry, annotation, declaration, manual
- [ ] <a id="read-excel-engine-xlrd"></a>`pandas.read_excel(engine='xlrd')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. Excel registry, annotation, declaration, manual
- [ ] <a id="read-excel-engine-none"></a>`pandas.read_excel(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="read-excel-keep-default-na-false"></a>`pandas.read_excel(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="read-excel-keep-default-na-true"></a>`pandas.read_excel(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="read-excel-na-filter-false"></a>`pandas.read_excel(na_filter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="read-excel-na-filter-true"></a>`pandas.read_excel(na_filter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="read-excel-parse-dates-false"></a>`pandas.read_excel(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration, manual
- [ ] <a id="read-excel-parse-dates-true"></a>`pandas.read_excel(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration, manual
- [ ] <a id="read-excel-verbose-false"></a>`pandas.read_excel(verbose=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="read-excel-verbose-true"></a>`pandas.read_excel(verbose=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual

<a id="section-pandas-read-feather"></a>

## [`pandas.read_feather`](../../reference/io.md#read-feather)

- [ ] <a id="read-feather-dtype-backend-numpy-nullable"></a>`pandas.read_feather(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="read-feather-dtype-backend-pyarrow"></a>`pandas.read_feather(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="read-feather-use-threads-false"></a>`pandas.read_feather(use_threads=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-feather-use-threads-true"></a>`pandas.read_feather(use_threads=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-read-fwf"></a>

## [`pandas.read_fwf`](../../reference/io.md#read-fwf)

- [ ] <a id="read-fwf-colspecs-infer"></a>`pandas.read_fwf(colspecs='infer')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="read-fwf-iterator-false"></a>`pandas.read_fwf(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration, manual
- [ ] <a id="read-fwf-iterator-true"></a>`pandas.read_fwf(iterator=True)` Check the result type and the return on omission. Place adjacent fields at their exact character boundaries. Compare explicit widths, inferred columns and short final rows. [`pandas.io.parsers.TextFileReader`](../../reference/io.md#io-parsers-textfilereader) · annotation, boolean default, declaration, manual

<a id="section-pandas-read-hdf"></a>

## [`pandas.read_hdf`](../../reference/io.md#read-hdf)

- [ ] <a id="read-hdf-iterator-false"></a>`pandas.read_hdf(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, manual
- [ ] <a id="read-hdf-iterator-true"></a>`pandas.read_hdf(iterator=True)` Check the result type and the return on omission. Compare fixed and table layouts, key selection, filters, compression and index metadata on a local store. [`pandas.io.pytables.TableIterator`](../../modules/pandas.io.pytables.md#io-pytables-tableiterator) · annotation, boolean default, manual
- [ ] <a id="read-hdf-mode-a"></a>`pandas.read_hdf(mode='a')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="read-hdf-mode-r"></a>`pandas.read_hdf(mode='r')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="read-hdf-mode-r-2"></a>`pandas.read_hdf(mode='r+')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual

<a id="section-pandas-read-html"></a>

## [`pandas.read_html`](../../reference/io.md#read-html)

- [ ] <a id="read-html-displayed-only-false"></a>`pandas.read_html(displayed_only=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-html-displayed-only-true"></a>`pandas.read_html(displayed_only=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-html-dtype-backend-numpy-nullable"></a>`pandas.read_html(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="read-html-dtype-backend-pyarrow"></a>`pandas.read_html(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="read-html-extract-links-all"></a>`pandas.read_html(extract_links='all')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-html-extract-links-body"></a>`pandas.read_html(extract_links='body')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-html-extract-links-footer"></a>`pandas.read_html(extract_links='footer')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-html-extract-links-header"></a>`pandas.read_html(extract_links='header')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-html-extract-links-none"></a>`pandas.read_html(extract_links=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-html-flavor-bs4"></a>`pandas.read_html(flavor='bs4')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-html-flavor-html5lib"></a>`pandas.read_html(flavor='html5lib')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-html-flavor-lxml"></a>`pandas.read_html(flavor='lxml')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-html-flavor-none"></a>`pandas.read_html(flavor=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="read-html-keep-default-na-false"></a>`pandas.read_html(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-html-keep-default-na-true"></a>`pandas.read_html(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-html-parse-dates-false"></a>`pandas.read_html(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, manual
- [ ] <a id="read-html-parse-dates-true"></a>`pandas.read_html(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, manual

<a id="section-pandas-read-iceberg"></a>

## [`pandas.read_iceberg`](../../reference/io.md#read-iceberg)

- [ ] <a id="read-iceberg-case-sensitive-false"></a>`pandas.read_iceberg(case_sensitive=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-iceberg-case-sensitive-true"></a>`pandas.read_iceberg(case_sensitive=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-read-json"></a>

## [`pandas.read_json`](../../reference/io.md#read-json)

- [ ] <a id="read-json-compression-bz2"></a>`pandas.read_json(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="read-json-compression-gzip"></a>`pandas.read_json(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="read-json-compression-infer"></a>`pandas.read_json(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="read-json-compression-tar"></a>`pandas.read_json(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="read-json-compression-xz"></a>`pandas.read_json(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="read-json-compression-zip"></a>`pandas.read_json(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="read-json-compression-zstd"></a>`pandas.read_json(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="read-json-convert-axes-false"></a>`pandas.read_json(convert_axes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="read-json-convert-axes-none"></a>`pandas.read_json(convert_axes=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="read-json-convert-axes-true"></a>`pandas.read_json(convert_axes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="read-json-convert-dates-false"></a>`pandas.read_json(convert_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="read-json-convert-dates-true"></a>`pandas.read_json(convert_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="read-json-dtype-false"></a>`pandas.read_json(dtype=False)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. docstring, manual
- [ ] <a id="read-json-dtype-none"></a>`pandas.read_json(dtype=None)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation
- [ ] <a id="read-json-dtype-true"></a>`pandas.read_json(dtype=True)` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. docstring, manual
- [ ] <a id="read-json-dtype-backend-numpy-nullable"></a>`pandas.read_json(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration, manual, manual list · [Trials](../trials.csv)
- [ ] <a id="read-json-dtype-backend-pyarrow"></a>`pandas.read_json(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration, manual, manual list · [Trials](../trials.csv)
- [ ] <a id="read-json-engine-pyarrow"></a>`pandas.read_json(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration, manual · [Trials](../trials.csv)
- [ ] <a id="read-json-engine-ujson"></a>`pandas.read_json(engine='ujson')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, declaration, manual · [Trials](../trials.csv)
- [ ] <a id="read-json-keep-default-dates-false"></a>`pandas.read_json(keep_default_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="read-json-keep-default-dates-true"></a>`pandas.read_json(keep_default_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="read-json-lines-false"></a>`pandas.read_json(lines=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="read-json-lines-true"></a>`pandas.read_json(lines=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="read-json-orient-columns"></a>`pandas.read_json(orient='columns')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. manual list
- [ ] <a id="read-json-orient-index"></a>`pandas.read_json(orient='index')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. manual list
- [ ] <a id="read-json-orient-records"></a>`pandas.read_json(orient='records')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. manual list
- [ ] <a id="read-json-orient-split"></a>`pandas.read_json(orient='split')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. manual list
- [ ] <a id="read-json-orient-table"></a>`pandas.read_json(orient='table')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. manual list
- [ ] <a id="read-json-orient-values"></a>`pandas.read_json(orient='values')` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. manual list
- [ ] <a id="read-json-orient-none"></a>`pandas.read_json(orient=None)` Reconstruct row labels, column labels and values from the chosen representation. Check duplicate keys and missing entries. annotation
- [ ] <a id="read-json-precise-float-false"></a>`pandas.read_json(precise_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="read-json-precise-float-true"></a>`pandas.read_json(precise_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="read-json-typ-frame"></a>`pandas.read_json(typ='frame')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="read-json-typ-series"></a>`pandas.read_json(typ='series')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual

<a id="section-pandas-read-orc"></a>

## [`pandas.read_orc`](../../reference/io.md#read-orc)

- [ ] <a id="read-orc-dtype-backend-numpy-nullable"></a>`pandas.read_orc(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="read-orc-dtype-backend-pyarrow"></a>`pandas.read_orc(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list

<a id="section-pandas-read-parquet"></a>

## [`pandas.read_parquet`](../../reference/io.md#read-parquet)

- [ ] <a id="read-parquet-dtype-backend-numpy-nullable"></a>`pandas.read_parquet(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list · [Trials](../trials.csv)
- [ ] <a id="read-parquet-dtype-backend-pyarrow"></a>`pandas.read_parquet(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list · [Trials](../trials.csv)
- [ ] <a id="read-parquet-engine-auto"></a>`pandas.read_parquet(engine='auto')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. docstring, manual · [Trials](../trials.csv)
- [ ] <a id="read-parquet-engine-fastparquet"></a>`pandas.read_parquet(engine='fastparquet')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. docstring, manual · [Trials](../trials.csv)
- [ ] <a id="read-parquet-engine-pyarrow"></a>`pandas.read_parquet(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. docstring, manual · [Trials](../trials.csv)

<a id="section-pandas-read-pickle"></a>

## [`pandas.read_pickle`](../../reference/io.md#read-pickle)

- [ ] <a id="read-pickle-compression-bz2"></a>`pandas.read_pickle(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-pickle-compression-gzip"></a>`pandas.read_pickle(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-pickle-compression-infer"></a>`pandas.read_pickle(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-pickle-compression-tar"></a>`pandas.read_pickle(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-pickle-compression-xz"></a>`pandas.read_pickle(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-pickle-compression-zip"></a>`pandas.read_pickle(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-pickle-compression-zstd"></a>`pandas.read_pickle(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation

<a id="section-pandas-read-sas"></a>

## [`pandas.read_sas`](../../reference/io.md#read-sas)

- [ ] <a id="read-sas-compression-bz2"></a>`pandas.read_sas(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="read-sas-compression-gzip"></a>`pandas.read_sas(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="read-sas-compression-infer"></a>`pandas.read_sas(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="read-sas-compression-tar"></a>`pandas.read_sas(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="read-sas-compression-xz"></a>`pandas.read_sas(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="read-sas-compression-zip"></a>`pandas.read_sas(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="read-sas-compression-zstd"></a>`pandas.read_sas(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation, declaration
- [ ] <a id="read-sas-encoding-infer"></a>`pandas.read_sas(encoding='infer')` Round trip non-ASCII text. Check malformed input, replacement policy and buffer type. docstring, manual
- [ ] <a id="read-sas-format-sas7bdat"></a>`pandas.read_sas(format='sas7bdat')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="read-sas-format-xport"></a>`pandas.read_sas(format='xport')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="read-sas-format-none"></a>`pandas.read_sas(format=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="read-sas-iterator-false"></a>`pandas.read_sas(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration, manual
- [ ] <a id="read-sas-iterator-true"></a>`pandas.read_sas(iterator=True)` Check the result type and the return on omission. Compare character decoding, date offsets, user-defined missing values and chunk offsets with the source records. [`pandas.api.typing.SASReader`](../../modules/pandas.api.typing.md#api-typing-sasreader) · annotation, boolean default, declaration, manual

<a id="section-pandas-read-spss"></a>

## [`pandas.read_spss`](../../reference/io.md#read-spss)

- [ ] <a id="read-spss-convert-categoricals-false"></a>`pandas.read_spss(convert_categoricals=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-spss-convert-categoricals-true"></a>`pandas.read_spss(convert_categoricals=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-spss-dtype-backend-numpy-nullable"></a>`pandas.read_spss(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="read-spss-dtype-backend-pyarrow"></a>`pandas.read_spss(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list

<a id="section-pandas-read-sql"></a>

## [`pandas.read_sql`](../../reference/io.md#read-sql)

- [ ] <a id="read-sql-coerce-float-false"></a>`pandas.read_sql(coerce_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-sql-coerce-float-true"></a>`pandas.read_sql(coerce_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-sql-dtype-backend-numpy-nullable"></a>`pandas.read_sql(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration, manual, manual list
- [ ] <a id="read-sql-dtype-backend-pyarrow"></a>`pandas.read_sql(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration, manual, manual list

<a id="section-pandas-read-sql-query"></a>

## [`pandas.read_sql_query`](../../reference/io.md#read-sql-query)

- [ ] <a id="read-sql-query-coerce-float-false"></a>`pandas.read_sql_query(coerce_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-sql-query-coerce-float-true"></a>`pandas.read_sql_query(coerce_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-sql-query-dtype-backend-numpy-nullable"></a>`pandas.read_sql_query(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration, manual, manual list
- [ ] <a id="read-sql-query-dtype-backend-pyarrow"></a>`pandas.read_sql_query(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration, manual, manual list

<a id="section-pandas-read-sql-table"></a>

## [`pandas.read_sql_table`](../../reference/io.md#read-sql-table)

- [ ] <a id="read-sql-table-coerce-float-false"></a>`pandas.read_sql_table(coerce_float=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-sql-table-coerce-float-true"></a>`pandas.read_sql_table(coerce_float=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-sql-table-dtype-backend-numpy-nullable"></a>`pandas.read_sql_table(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration, manual, manual list
- [ ] <a id="read-sql-table-dtype-backend-pyarrow"></a>`pandas.read_sql_table(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, declaration, manual, manual list

<a id="section-pandas-read-stata"></a>

## [`pandas.read_stata`](../../reference/io.md#read-stata)

- [ ] <a id="read-stata-compression-bz2"></a>`pandas.read_stata(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-stata-compression-gzip"></a>`pandas.read_stata(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-stata-compression-infer"></a>`pandas.read_stata(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-stata-compression-tar"></a>`pandas.read_stata(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-stata-compression-xz"></a>`pandas.read_stata(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-stata-compression-zip"></a>`pandas.read_stata(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-stata-compression-zstd"></a>`pandas.read_stata(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-stata-convert-categoricals-false"></a>`pandas.read_stata(convert_categoricals=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-stata-convert-categoricals-true"></a>`pandas.read_stata(convert_categoricals=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-stata-convert-dates-false"></a>`pandas.read_stata(convert_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-stata-convert-dates-true"></a>`pandas.read_stata(convert_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-stata-convert-missing-false"></a>`pandas.read_stata(convert_missing=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-stata-convert-missing-true"></a>`pandas.read_stata(convert_missing=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-stata-iterator-false"></a>`pandas.read_stata(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, manual
- [ ] <a id="read-stata-iterator-true"></a>`pandas.read_stata(iterator=True)` Check the result type and the return on omission. Round trip labels, extended missing codes, time units and strings across supported Stata formats. [`pandas.io.stata.StataReader`](../../modules/pandas.io.stata.md#io-stata-statareader) · annotation, boolean default, manual
- [ ] <a id="read-stata-order-categoricals-false"></a>`pandas.read_stata(order_categoricals=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-stata-order-categoricals-true"></a>`pandas.read_stata(order_categoricals=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-stata-preserve-dtypes-false"></a>`pandas.read_stata(preserve_dtypes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-stata-preserve-dtypes-true"></a>`pandas.read_stata(preserve_dtypes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-read-table"></a>

## [`pandas.read_table`](../../reference/io.md#read-table)

- [ ] <a id="read-table-cache-dates-false"></a>`pandas.read_table(cache_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-cache-dates-true"></a>`pandas.read_table(cache_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-compression-bz2"></a>`pandas.read_table(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-table-compression-gzip"></a>`pandas.read_table(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-table-compression-infer"></a>`pandas.read_table(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-table-compression-tar"></a>`pandas.read_table(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-table-compression-xz"></a>`pandas.read_table(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-table-compression-zip"></a>`pandas.read_table(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-table-compression-zstd"></a>`pandas.read_table(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-table-date-format-iso8601"></a>`pandas.read_table(date_format='ISO8601')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="read-table-date-format-mixed"></a>`pandas.read_table(date_format='mixed')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="read-table-date-format-none"></a>`pandas.read_table(date_format=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="read-table-dayfirst-false"></a>`pandas.read_table(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, manual
- [ ] <a id="read-table-dayfirst-true"></a>`pandas.read_table(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, manual
- [ ] <a id="read-table-doublequote-false"></a>`pandas.read_table(doublequote=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-doublequote-true"></a>`pandas.read_table(doublequote=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-dtype-backend-numpy-nullable"></a>`pandas.read_table(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="read-table-dtype-backend-pyarrow"></a>`pandas.read_table(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="read-table-engine-c"></a>`pandas.read_table(engine='c')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual
- [ ] <a id="read-table-engine-pyarrow"></a>`pandas.read_table(engine='pyarrow')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual
- [ ] <a id="read-table-engine-python"></a>`pandas.read_table(engine='python')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual
- [ ] <a id="read-table-engine-python-fwf"></a>`pandas.read_table(engine='python-fwf')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="read-table-engine-none"></a>`pandas.read_table(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="read-table-float-precision-high"></a>`pandas.read_table(float_precision='high')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-table-float-precision-legacy"></a>`pandas.read_table(float_precision='legacy')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-table-float-precision-round-trip"></a>`pandas.read_table(float_precision='round_trip')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-table-float-precision-none"></a>`pandas.read_table(float_precision=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="read-table-header-infer"></a>`pandas.read_table(header='infer')` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, manual, manual list
- [ ] <a id="read-table-index-col-false"></a>`pandas.read_table(index_col=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="read-table-index-col-none"></a>`pandas.read_table(index_col=None)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation
- [ ] <a id="read-table-iterator-false"></a>`pandas.read_table(iterator=False)` Reassemble consecutive chunks including the final short chunk. Check inference, exhaustion and file ownership. annotation, boolean default, declaration, manual
- [ ] <a id="read-table-iterator-true"></a>`pandas.read_table(iterator=True)` Check the result type and the return on omission. Vary quoting, delimiters, embedded newlines and missing tokens. Compare engines and concatenate chunks before checking values, dtypes and row numbers. [`pandas.io.parsers.TextFileReader`](../../reference/io.md#io-parsers-textfilereader) · annotation, boolean default, declaration, manual
- [ ] <a id="read-table-keep-default-na-false"></a>`pandas.read_table(keep_default_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-keep-default-na-true"></a>`pandas.read_table(keep_default_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-low-memory-false"></a>`pandas.read_table(low_memory=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-low-memory-true"></a>`pandas.read_table(low_memory=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-memory-map-false"></a>`pandas.read_table(memory_map=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-memory-map-true"></a>`pandas.read_table(memory_map=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-na-filter-false"></a>`pandas.read_table(na_filter=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-na-filter-true"></a>`pandas.read_table(na_filter=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-on-bad-lines-error"></a>`pandas.read_table(on_bad_lines='error')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list
- [ ] <a id="read-table-on-bad-lines-skip"></a>`pandas.read_table(on_bad_lines='skip')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list
- [ ] <a id="read-table-on-bad-lines-warn"></a>`pandas.read_table(on_bad_lines='warn')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual, manual list
- [ ] <a id="read-table-parse-dates-false"></a>`pandas.read_table(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, manual
- [ ] <a id="read-table-parse-dates-none"></a>`pandas.read_table(parse_dates=None)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="read-table-parse-dates-true"></a>`pandas.read_table(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, manual
- [ ] <a id="read-table-quoting-0"></a>`pandas.read_table(quoting=0)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="read-table-quoting-1"></a>`pandas.read_table(quoting=1)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="read-table-quoting-2"></a>`pandas.read_table(quoting=2)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="read-table-quoting-3"></a>`pandas.read_table(quoting=3)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="read-table-skip-blank-lines-false"></a>`pandas.read_table(skip_blank_lines=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-skip-blank-lines-true"></a>`pandas.read_table(skip_blank_lines=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-skipinitialspace-false"></a>`pandas.read_table(skipinitialspace=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-table-skipinitialspace-true"></a>`pandas.read_table(skipinitialspace=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-read-xml"></a>

## [`pandas.read_xml`](../../reference/io.md#read-xml)

- [ ] <a id="read-xml-attrs-only-false"></a>`pandas.read_xml(attrs_only=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-xml-attrs-only-true"></a>`pandas.read_xml(attrs_only=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-xml-compression-bz2"></a>`pandas.read_xml(compression='bz2')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-xml-compression-gzip"></a>`pandas.read_xml(compression='gzip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-xml-compression-infer"></a>`pandas.read_xml(compression='infer')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-xml-compression-tar"></a>`pandas.read_xml(compression='tar')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-xml-compression-xz"></a>`pandas.read_xml(compression='xz')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-xml-compression-zip"></a>`pandas.read_xml(compression='zip')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-xml-compression-zstd"></a>`pandas.read_xml(compression='zstd')` Round trip a small stream. Inspect format markers, suffix inference, archive members and ownership. annotation
- [ ] <a id="read-xml-dtype-backend-numpy-nullable"></a>`pandas.read_xml(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="read-xml-dtype-backend-pyarrow"></a>`pandas.read_xml(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="read-xml-elems-only-false"></a>`pandas.read_xml(elems_only=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-xml-elems-only-true"></a>`pandas.read_xml(elems_only=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="read-xml-parse-dates-false"></a>`pandas.read_xml(parse_dates=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, manual
- [ ] <a id="read-xml-parse-dates-none"></a>`pandas.read_xml(parse_dates=None)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation
- [ ] <a id="read-xml-parse-dates-true"></a>`pandas.read_xml(parse_dates=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, manual
- [ ] <a id="read-xml-parser-etree"></a>`pandas.read_xml(parser='etree')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="read-xml-parser-lxml"></a>`pandas.read_xml(parser='lxml')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
