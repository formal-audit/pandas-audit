# Callable parameters

[All topics](../README.md) · [Index](README.md) · [Evidence](callbacks.csv) · [Audit guide](../guide.md)

Test a deterministic callable with recorded inputs, then a callable that raises. Declarations can describe a container of callables.

<a id="section-pandas-categorical-map"></a>

## [`pandas.Categorical.map`](../reference/arrays.md#categorical-map)

- [ ] <a id="categorical-map-mapper"></a>`pandas.Categorical.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-categorical-rename-categories"></a>

## [`pandas.Categorical.rename_categories`](../reference/arrays.md#categorical-rename-categories)

- [ ] <a id="categorical-rename-categories-new-categories"></a>`pandas.Categorical.rename_categories(new_categories=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-categoricalindex-map"></a>

## [`pandas.CategoricalIndex.map`](../reference/indexing.md#categoricalindex-map)

- [ ] <a id="categoricalindex-map-mapper"></a>`pandas.CategoricalIndex.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-categoricalindex-rename-categories"></a>

## [`pandas.CategoricalIndex.rename_categories`](../reference/indexing.md#categoricalindex-rename-categories)

- [ ] <a id="categoricalindex-rename-categories-new-categories"></a>`pandas.CategoricalIndex.rename_categories(new_categories=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-categoricalindex-sort-values"></a>

## [`pandas.CategoricalIndex.sort_values`](../objects/pandas/CategoricalIndex.md#categoricalindex-sort-values)

- [ ] <a id="categoricalindex-sort-values-key"></a>`pandas.CategoricalIndex.sort_values(key=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-categoricalindex-str-replace"></a>

## [`pandas.CategoricalIndex.str.replace`](../objects/pandas/CategoricalIndex.str.md#categoricalindex-str-replace)

- [ ] <a id="categoricalindex-str-replace-repl"></a>`pandas.CategoricalIndex.str.replace(repl=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-agg"></a>

## [`pandas.DataFrame.agg`](../reference/frame.md#dataframe-agg)

- [ ] <a id="dataframe-agg-func"></a>`pandas.DataFrame.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-dataframe-aggregate"></a>

## [`pandas.DataFrame.aggregate`](../reference/frame.md#dataframe-aggregate)

- [ ] <a id="dataframe-aggregate-func"></a>`pandas.DataFrame.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-dataframe-apply"></a>

## [`pandas.DataFrame.apply`](../reference/frame.md#dataframe-apply)

- [ ] <a id="dataframe-apply-engine"></a>`pandas.DataFrame.apply(engine=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="dataframe-apply-func"></a>`pandas.DataFrame.apply(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-dataframe-assign"></a>

## [`pandas.DataFrame.assign`](../reference/frame.md#dataframe-assign)

- [ ] <a id="dataframe-assign-kwargs"></a>`pandas.DataFrame.assign(kwargs=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-combine"></a>

## [`pandas.DataFrame.combine`](../reference/frame.md#dataframe-combine)

- [ ] <a id="dataframe-combine-func"></a>`pandas.DataFrame.combine(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-dataframe-corr"></a>

## [`pandas.DataFrame.corr`](../reference/frame.md#dataframe-corr)

- [ ] <a id="dataframe-corr-method"></a>`pandas.DataFrame.corr(method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-corrwith"></a>

## [`pandas.DataFrame.corrwith`](../reference/frame.md#dataframe-corrwith)

- [ ] <a id="dataframe-corrwith-method"></a>`pandas.DataFrame.corrwith(method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-filter"></a>

## [`pandas.DataFrame.filter`](../reference/frame.md#dataframe-filter)

- [ ] <a id="dataframe-filter-arg"></a>`pandas.DataFrame.filter(arg=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.
- [ ] <a id="dataframe-filter-cond"></a>`pandas.DataFrame.filter(cond=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-dataframe-groupby"></a>

## [`pandas.DataFrame.groupby`](../reference/frame.md#dataframe-groupby)

- [ ] <a id="dataframe-groupby-by"></a>`pandas.DataFrame.groupby(by=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-dataframe-map"></a>

## [`pandas.DataFrame.map`](../reference/frame.md#dataframe-map)

- [ ] <a id="dataframe-map-func"></a>`pandas.DataFrame.map(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-dataframe-mask"></a>

## [`pandas.DataFrame.mask`](../reference/frame.md#dataframe-mask)

- [ ] <a id="dataframe-mask-cond"></a>`pandas.DataFrame.mask(cond=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.
- [ ] <a id="dataframe-mask-other"></a>`pandas.DataFrame.mask(other=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-dataframe-pipe"></a>

## [`pandas.DataFrame.pipe`](../reference/frame.md#dataframe-pipe)

- [ ] <a id="dataframe-pipe-func"></a>`pandas.DataFrame.pipe(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-dataframe-pivot-table"></a>

## [`pandas.DataFrame.pivot_table`](../reference/frame.md#dataframe-pivot-table)

- [ ] <a id="dataframe-pivot-table-aggfunc"></a>`pandas.DataFrame.pivot_table(aggfunc=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-dataframe-plot-density"></a>

## [`pandas.DataFrame.plot.density`](../reference/frame.md#dataframe-plot-density)

- [ ] <a id="dataframe-plot-density-bw-method"></a>`pandas.DataFrame.plot.density(bw_method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-plot-hexbin"></a>

## [`pandas.DataFrame.plot.hexbin`](../reference/frame.md#dataframe-plot-hexbin)

- [ ] <a id="dataframe-plot-hexbin-reduce-c-function"></a>`pandas.DataFrame.plot.hexbin(reduce_C_function=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-plot-kde"></a>

## [`pandas.DataFrame.plot.kde`](../reference/frame.md#dataframe-plot-kde)

- [ ] <a id="dataframe-plot-kde-bw-method"></a>`pandas.DataFrame.plot.kde(bw_method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-rename"></a>

## [`pandas.DataFrame.rename`](../reference/frame.md#dataframe-rename)

- [ ] <a id="dataframe-rename-columns"></a>`pandas.DataFrame.rename(columns=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="dataframe-rename-index"></a>`pandas.DataFrame.rename(index=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="dataframe-rename-mapper"></a>`pandas.DataFrame.rename(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-dataframe-rename-axis"></a>

## [`pandas.DataFrame.rename_axis`](../reference/frame.md#dataframe-rename-axis)

- [ ] <a id="dataframe-rename-axis-columns"></a>`pandas.DataFrame.rename_axis(columns=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="dataframe-rename-axis-index"></a>`pandas.DataFrame.rename_axis(index=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-select"></a>

## [`pandas.DataFrame.select`](../reference/frame.md#dataframe-select)

- [ ] <a id="dataframe-select-kwargs"></a>`pandas.DataFrame.select(kwargs=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-sort-index"></a>

## [`pandas.DataFrame.sort_index`](../reference/frame.md#dataframe-sort-index)

- [ ] <a id="dataframe-sort-index-key"></a>`pandas.DataFrame.sort_index(key=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-dataframe-sort-values"></a>

## [`pandas.DataFrame.sort_values`](../reference/frame.md#dataframe-sort-values)

- [ ] <a id="dataframe-sort-values-key"></a>`pandas.DataFrame.sort_values(key=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-dataframe-to-csv"></a>

## [`pandas.DataFrame.to_csv`](../reference/io.md#dataframe-to-csv)

- [ ] <a id="dataframe-to-csv-float-format"></a>`pandas.DataFrame.to_csv(float_format=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-to-html"></a>

## [`pandas.DataFrame.to_html`](../reference/io.md#dataframe-to-html)

- [ ] <a id="dataframe-to-html-float-format"></a>`pandas.DataFrame.to_html(float_format=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-to-json"></a>

## [`pandas.DataFrame.to_json`](../reference/io.md#dataframe-to-json)

- [ ] <a id="dataframe-to-json-default-handler"></a>`pandas.DataFrame.to_json(default_handler=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-to-latex"></a>

## [`pandas.DataFrame.to_latex`](../reference/io.md#dataframe-to-latex)

- [ ] <a id="dataframe-to-latex-float-format"></a>`pandas.DataFrame.to_latex(float_format=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="dataframe-to-latex-formatters"></a>`pandas.DataFrame.to_latex(formatters=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-to-sql"></a>

## [`pandas.DataFrame.to_sql`](../reference/io.md#dataframe-to-sql)

- [ ] <a id="dataframe-to-sql-method"></a>`pandas.DataFrame.to_sql(method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-to-string"></a>

## [`pandas.DataFrame.to_string`](../reference/frame.md#dataframe-to-string)

- [ ] <a id="dataframe-to-string-float-format"></a>`pandas.DataFrame.to_string(float_format=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-dataframe-transform"></a>

## [`pandas.DataFrame.transform`](../reference/frame.md#dataframe-transform)

- [ ] <a id="dataframe-transform-func"></a>`pandas.DataFrame.transform(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-dataframe-update"></a>

## [`pandas.DataFrame.update`](../reference/frame.md#dataframe-update)

- [ ] <a id="dataframe-update-filter-func"></a>`pandas.DataFrame.update(filter_func=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-dataframe-where"></a>

## [`pandas.DataFrame.where`](../reference/frame.md#dataframe-where)

- [ ] <a id="dataframe-where-cond"></a>`pandas.DataFrame.where(cond=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.
- [ ] <a id="dataframe-where-other"></a>`pandas.DataFrame.where(other=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-datetimeindex-map"></a>

## [`pandas.DatetimeIndex.map`](../objects/pandas/DatetimeIndex.md#datetimeindex-map)

- [ ] <a id="datetimeindex-map-mapper"></a>`pandas.DatetimeIndex.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-datetimeindex-sort-values"></a>

## [`pandas.DatetimeIndex.sort_values`](../objects/pandas/DatetimeIndex.md#datetimeindex-sort-values)

- [ ] <a id="datetimeindex-sort-values-key"></a>`pandas.DatetimeIndex.sort_values(key=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-excelfile-parse"></a>

## [`pandas.ExcelFile.parse`](../reference/io.md#excelfile-parse)

- [ ] <a id="excelfile-parse-skiprows"></a>`pandas.ExcelFile.parse(skiprows=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.
- [ ] <a id="excelfile-parse-usecols"></a>`pandas.ExcelFile.parse(usecols=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-index-map"></a>

## [`pandas.Index.map`](../reference/indexing.md#index-map)

- [ ] <a id="index-map-mapper"></a>`pandas.Index.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-index-sort-values"></a>

## [`pandas.Index.sort_values`](../reference/indexing.md#index-sort-values)

- [ ] <a id="index-sort-values-key"></a>`pandas.Index.sort_values(key=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-index-str-replace"></a>

## [`pandas.Index.str.replace`](../objects/pandas/Index.str.md#index-str-replace)

- [ ] <a id="index-str-replace-repl"></a>`pandas.Index.str.replace(repl=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-intervalindex-map"></a>

## [`pandas.IntervalIndex.map`](../objects/pandas/IntervalIndex.md#intervalindex-map)

- [ ] <a id="intervalindex-map-mapper"></a>`pandas.IntervalIndex.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-intervalindex-sort-values"></a>

## [`pandas.IntervalIndex.sort_values`](../objects/pandas/IntervalIndex.md#intervalindex-sort-values)

- [ ] <a id="intervalindex-sort-values-key"></a>`pandas.IntervalIndex.sort_values(key=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-multiindex-map"></a>

## [`pandas.MultiIndex.map`](../objects/pandas/MultiIndex.md#multiindex-map)

- [ ] <a id="multiindex-map-mapper"></a>`pandas.MultiIndex.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-multiindex-sort-values"></a>

## [`pandas.MultiIndex.sort_values`](../objects/pandas/MultiIndex.md#multiindex-sort-values)

- [ ] <a id="multiindex-sort-values-key"></a>`pandas.MultiIndex.sort_values(key=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-namedagg"></a>

## [`pandas.NamedAgg`](../reference/groupby.md#namedagg)

- [ ] <a id="namedagg-aggfunc"></a>`pandas.NamedAgg(aggfunc=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-namedfunc"></a>

## [`pandas.NamedFunc`](../modules/pandas.md#namedfunc)

- [ ] <a id="namedfunc-aggfunc"></a>`pandas.NamedFunc(aggfunc=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-periodindex-map"></a>

## [`pandas.PeriodIndex.map`](../objects/pandas/PeriodIndex.md#periodindex-map)

- [ ] <a id="periodindex-map-mapper"></a>`pandas.PeriodIndex.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-periodindex-sort-values"></a>

## [`pandas.PeriodIndex.sort_values`](../objects/pandas/PeriodIndex.md#periodindex-sort-values)

- [ ] <a id="periodindex-sort-values-key"></a>`pandas.PeriodIndex.sort_values(key=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-rangeindex-map"></a>

## [`pandas.RangeIndex.map`](../objects/pandas/RangeIndex.md#rangeindex-map)

- [ ] <a id="rangeindex-map-mapper"></a>`pandas.RangeIndex.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-rangeindex-sort-values"></a>

## [`pandas.RangeIndex.sort_values`](../objects/pandas/RangeIndex.md#rangeindex-sort-values)

- [ ] <a id="rangeindex-sort-values-key"></a>`pandas.RangeIndex.sort_values(key=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-series-agg"></a>

## [`pandas.Series.agg`](../reference/series.md#series-agg)

- [ ] <a id="series-agg-func"></a>`pandas.Series.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-series-aggregate"></a>

## [`pandas.Series.aggregate`](../reference/series.md#series-aggregate)

- [ ] <a id="series-aggregate-func"></a>`pandas.Series.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-series-apply"></a>

## [`pandas.Series.apply`](../reference/series.md#series-apply)

- [ ] <a id="series-apply-func"></a>`pandas.Series.apply(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-series-cat-rename-categories"></a>

## [`pandas.Series.cat.rename_categories`](../reference/series.md#series-cat-rename-categories)

- [ ] <a id="series-cat-rename-categories-new-categories"></a>`pandas.Series.cat.rename_categories(new_categories=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-series-combine"></a>

## [`pandas.Series.combine`](../reference/series.md#series-combine)

- [ ] <a id="series-combine-func"></a>`pandas.Series.combine(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-series-corr"></a>

## [`pandas.Series.corr`](../reference/series.md#series-corr)

- [ ] <a id="series-corr-method"></a>`pandas.Series.corr(method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-series-filter"></a>

## [`pandas.Series.filter`](../reference/series.md#series-filter)

- [ ] <a id="series-filter-arg"></a>`pandas.Series.filter(arg=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.
- [ ] <a id="series-filter-cond"></a>`pandas.Series.filter(cond=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-series-groupby"></a>

## [`pandas.Series.groupby`](../reference/series.md#series-groupby)

- [ ] <a id="series-groupby-by"></a>`pandas.Series.groupby(by=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-series-map"></a>

## [`pandas.Series.map`](../reference/series.md#series-map)

- [ ] <a id="series-map-engine"></a>`pandas.Series.map(engine=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="series-map-func"></a>`pandas.Series.map(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-series-mask"></a>

## [`pandas.Series.mask`](../reference/series.md#series-mask)

- [ ] <a id="series-mask-cond"></a>`pandas.Series.mask(cond=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.
- [ ] <a id="series-mask-other"></a>`pandas.Series.mask(other=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-series-pipe"></a>

## [`pandas.Series.pipe`](../reference/series.md#series-pipe)

- [ ] <a id="series-pipe-func"></a>`pandas.Series.pipe(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-series-plot-density"></a>

## [`pandas.Series.plot.density`](../reference/series.md#series-plot-density)

- [ ] <a id="series-plot-density-bw-method"></a>`pandas.Series.plot.density(bw_method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-series-plot-hexbin"></a>

## [`pandas.Series.plot.hexbin`](../objects/pandas/Series.plot.md#series-plot-hexbin)

- [ ] <a id="series-plot-hexbin-reduce-c-function"></a>`pandas.Series.plot.hexbin(reduce_C_function=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-series-plot-kde"></a>

## [`pandas.Series.plot.kde`](../reference/series.md#series-plot-kde)

- [ ] <a id="series-plot-kde-bw-method"></a>`pandas.Series.plot.kde(bw_method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-series-reindex"></a>

## [`pandas.Series.reindex`](../reference/series.md#series-reindex)

- [ ] <a id="series-reindex-index"></a>`pandas.Series.reindex(index=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-series-rename"></a>

## [`pandas.Series.rename`](../reference/series.md#series-rename)

- [ ] <a id="series-rename-index"></a>`pandas.Series.rename(index=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-series-rename-axis"></a>

## [`pandas.Series.rename_axis`](../reference/series.md#series-rename-axis)

- [ ] <a id="series-rename-axis-index"></a>`pandas.Series.rename_axis(index=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-series-sort-index"></a>

## [`pandas.Series.sort_index`](../reference/series.md#series-sort-index)

- [ ] <a id="series-sort-index-key"></a>`pandas.Series.sort_index(key=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-series-sort-values"></a>

## [`pandas.Series.sort_values`](../reference/series.md#series-sort-values)

- [ ] <a id="series-sort-values-key"></a>`pandas.Series.sort_values(key=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-series-str-replace"></a>

## [`pandas.Series.str.replace`](../reference/series.md#series-str-replace)

- [ ] <a id="series-str-replace-repl"></a>`pandas.Series.str.replace(repl=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-series-to-csv"></a>

## [`pandas.Series.to_csv`](../reference/series.md#series-to-csv)

- [ ] <a id="series-to-csv-float-format"></a>`pandas.Series.to_csv(float_format=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-series-to-json"></a>

## [`pandas.Series.to_json`](../reference/series.md#series-to-json)

- [ ] <a id="series-to-json-default-handler"></a>`pandas.Series.to_json(default_handler=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-series-to-latex"></a>

## [`pandas.Series.to_latex`](../reference/series.md#series-to-latex)

- [ ] <a id="series-to-latex-float-format"></a>`pandas.Series.to_latex(float_format=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="series-to-latex-formatters"></a>`pandas.Series.to_latex(formatters=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-series-to-sql"></a>

## [`pandas.Series.to_sql`](../reference/series.md#series-to-sql)

- [ ] <a id="series-to-sql-method"></a>`pandas.Series.to_sql(method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-series-to-string"></a>

## [`pandas.Series.to_string`](../reference/series.md#series-to-string)

- [ ] <a id="series-to-string-float-format"></a>`pandas.Series.to_string(float_format=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-series-transform"></a>

## [`pandas.Series.transform`](../reference/series.md#series-transform)

- [ ] <a id="series-transform-func"></a>`pandas.Series.transform(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-series-where"></a>

## [`pandas.Series.where`](../reference/series.md#series-where)

- [ ] <a id="series-where-cond"></a>`pandas.Series.where(cond=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.
- [ ] <a id="series-where-other"></a>`pandas.Series.where(other=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-timedeltaindex-map"></a>

## [`pandas.TimedeltaIndex.map`](../objects/pandas/TimedeltaIndex.md#timedeltaindex-map)

- [ ] <a id="timedeltaindex-map-mapper"></a>`pandas.TimedeltaIndex.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-timedeltaindex-sort-values"></a>

## [`pandas.TimedeltaIndex.sort_values`](../objects/pandas/TimedeltaIndex.md#timedeltaindex-sort-values)

- [ ] <a id="timedeltaindex-sort-values-key"></a>`pandas.TimedeltaIndex.sort_values(key=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-api-executors-baseexecutionengine-apply"></a>

## [`pandas.api.executors.BaseExecutionEngine.apply`](../objects/api.executors/BaseExecutionEngine.md#api-executors-baseexecutionengine-apply)

- [ ] <a id="api-executors-baseexecutionengine-apply-decorator"></a>`pandas.api.executors.BaseExecutionEngine.apply(decorator=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="api-executors-baseexecutionengine-apply-func"></a>`pandas.api.executors.BaseExecutionEngine.apply(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-executors-baseexecutionengine-map"></a>

## [`pandas.api.executors.BaseExecutionEngine.map`](../objects/api.executors/BaseExecutionEngine.md#api-executors-baseexecutionengine-map)

- [ ] <a id="api-executors-baseexecutionengine-map-decorator"></a>`pandas.api.executors.BaseExecutionEngine.map(decorator=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="api-executors-baseexecutionengine-map-func"></a>`pandas.api.executors.BaseExecutionEngine.map(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-extensions-extensionarray-map"></a>

## [`pandas.api.extensions.ExtensionArray.map`](../objects/api.extensions/ExtensionArray.md#api-extensions-extensionarray-map)

- [ ] <a id="api-extensions-extensionarray-map-mapper"></a>`pandas.api.extensions.ExtensionArray.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-api-typing-dataframegroupby-agg"></a>

## [`pandas.api.typing.DataFrameGroupBy.agg`](../reference/groupby.md#api-typing-dataframegroupby-agg)

- [ ] <a id="api-typing-dataframegroupby-agg-func"></a>`pandas.api.typing.DataFrameGroupBy.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-dataframegroupby-aggregate"></a>

## [`pandas.api.typing.DataFrameGroupBy.aggregate`](../reference/groupby.md#api-typing-dataframegroupby-aggregate)

- [ ] <a id="api-typing-dataframegroupby-aggregate-func"></a>`pandas.api.typing.DataFrameGroupBy.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-dataframegroupby-apply"></a>

## [`pandas.api.typing.DataFrameGroupBy.apply`](../reference/groupby.md#api-typing-dataframegroupby-apply)

- [ ] <a id="api-typing-dataframegroupby-apply-func"></a>`pandas.api.typing.DataFrameGroupBy.apply(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-dataframegroupby-corr"></a>

## [`pandas.api.typing.DataFrameGroupBy.corr`](../reference/groupby.md#api-typing-dataframegroupby-corr)

- [ ] <a id="api-typing-dataframegroupby-corr-method"></a>`pandas.api.typing.DataFrameGroupBy.corr(method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-api-typing-dataframegroupby-corrwith"></a>

## [`pandas.api.typing.DataFrameGroupBy.corrwith`](../reference/groupby.md#api-typing-dataframegroupby-corrwith)

- [ ] <a id="api-typing-dataframegroupby-corrwith-method"></a>`pandas.api.typing.DataFrameGroupBy.corrwith(method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-api-typing-dataframegroupby-filter"></a>

## [`pandas.api.typing.DataFrameGroupBy.filter`](../reference/groupby.md#api-typing-dataframegroupby-filter)

- [ ] <a id="api-typing-dataframegroupby-filter-func"></a>`pandas.api.typing.DataFrameGroupBy.filter(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-dataframegroupby-pipe"></a>

## [`pandas.api.typing.DataFrameGroupBy.pipe`](../reference/groupby.md#api-typing-dataframegroupby-pipe)

- [ ] <a id="api-typing-dataframegroupby-pipe-func"></a>`pandas.api.typing.DataFrameGroupBy.pipe(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-dataframegroupby-transform"></a>

## [`pandas.api.typing.DataFrameGroupBy.transform`](../reference/groupby.md#api-typing-dataframegroupby-transform)

- [ ] <a id="api-typing-dataframegroupby-transform-func"></a>`pandas.api.typing.DataFrameGroupBy.transform(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-agg"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.agg`](../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-agg)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-agg-func"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-aggregate"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.aggregate`](../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-aggregate)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-aggregate-func"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-apply"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.apply`](../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-apply)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-apply-func"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.apply(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-pipe"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.pipe`](../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-pipe)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-pipe-func"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.pipe(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-datetimeindexresamplergroupby-transform"></a>

## [`pandas.api.typing.DatetimeIndexResamplerGroupBy.transform`](../objects/api.typing/DatetimeIndexResamplerGroupBy.md#api-typing-datetimeindexresamplergroupby-transform)

- [ ] <a id="api-typing-datetimeindexresamplergroupby-transform-arg"></a>`pandas.api.typing.DatetimeIndexResamplerGroupBy.transform(arg=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-expanding-agg"></a>

## [`pandas.api.typing.Expanding.agg`](../objects/api.typing/Expanding.md#api-typing-expanding-agg)

- [ ] <a id="api-typing-expanding-agg-func"></a>`pandas.api.typing.Expanding.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-expanding-aggregate"></a>

## [`pandas.api.typing.Expanding.aggregate`](../reference/window.md#api-typing-expanding-aggregate)

- [ ] <a id="api-typing-expanding-aggregate-func"></a>`pandas.api.typing.Expanding.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-expanding-apply"></a>

## [`pandas.api.typing.Expanding.apply`](../reference/window.md#api-typing-expanding-apply)

- [ ] <a id="api-typing-expanding-apply-func"></a>`pandas.api.typing.Expanding.apply(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-expanding-pipe"></a>

## [`pandas.api.typing.Expanding.pipe`](../reference/window.md#api-typing-expanding-pipe)

- [ ] <a id="api-typing-expanding-pipe-func"></a>`pandas.api.typing.Expanding.pipe(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-expandinggroupby-agg"></a>

## [`pandas.api.typing.ExpandingGroupBy.agg`](../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-agg)

- [ ] <a id="api-typing-expandinggroupby-agg-func"></a>`pandas.api.typing.ExpandingGroupBy.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-expandinggroupby-aggregate"></a>

## [`pandas.api.typing.ExpandingGroupBy.aggregate`](../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-aggregate)

- [ ] <a id="api-typing-expandinggroupby-aggregate-func"></a>`pandas.api.typing.ExpandingGroupBy.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-expandinggroupby-apply"></a>

## [`pandas.api.typing.ExpandingGroupBy.apply`](../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-apply)

- [ ] <a id="api-typing-expandinggroupby-apply-func"></a>`pandas.api.typing.ExpandingGroupBy.apply(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-expandinggroupby-pipe"></a>

## [`pandas.api.typing.ExpandingGroupBy.pipe`](../objects/api.typing/ExpandingGroupBy.md#api-typing-expandinggroupby-pipe)

- [ ] <a id="api-typing-expandinggroupby-pipe-func"></a>`pandas.api.typing.ExpandingGroupBy.pipe(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-exponentialmovingwindow-agg"></a>

## [`pandas.api.typing.ExponentialMovingWindow.agg`](../objects/api.typing/ExponentialMovingWindow.md#api-typing-exponentialmovingwindow-agg)

- [ ] <a id="api-typing-exponentialmovingwindow-agg-func"></a>`pandas.api.typing.ExponentialMovingWindow.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-exponentialmovingwindow-aggregate"></a>

## [`pandas.api.typing.ExponentialMovingWindow.aggregate`](../objects/api.typing/ExponentialMovingWindow.md#api-typing-exponentialmovingwindow-aggregate)

- [ ] <a id="api-typing-exponentialmovingwindow-aggregate-func"></a>`pandas.api.typing.ExponentialMovingWindow.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-exponentialmovingwindowgroupby-agg"></a>

## [`pandas.api.typing.ExponentialMovingWindowGroupBy.agg`](../objects/api.typing/ExponentialMovingWindowGroupBy.md#api-typing-exponentialmovingwindowgroupby-agg)

- [ ] <a id="api-typing-exponentialmovingwindowgroupby-agg-func"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-exponentialmovingwindowgroupby-aggregate"></a>

## [`pandas.api.typing.ExponentialMovingWindowGroupBy.aggregate`](../objects/api.typing/ExponentialMovingWindowGroupBy.md#api-typing-exponentialmovingwindowgroupby-aggregate)

- [ ] <a id="api-typing-exponentialmovingwindowgroupby-aggregate-func"></a>`pandas.api.typing.ExponentialMovingWindowGroupBy.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-expression"></a>

## [`pandas.api.typing.Expression`](../reference/general_functions.md#api-typing-expression)

- [ ] <a id="api-typing-expression-func"></a>`pandas.api.typing.Expression(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-expression-array-ufunc"></a>

## [`pandas.api.typing.Expression.__array_ufunc__`](../objects/api.typing/Expression.md#api-typing-expression-array-ufunc)

- [ ] <a id="api-typing-expression-array-ufunc-ufunc"></a>`pandas.api.typing.Expression.__array_ufunc__(ufunc=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-api-typing-periodindexresamplergroupby-agg"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.agg`](../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-agg)

- [ ] <a id="api-typing-periodindexresamplergroupby-agg-func"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-periodindexresamplergroupby-aggregate"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.aggregate`](../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-aggregate)

- [ ] <a id="api-typing-periodindexresamplergroupby-aggregate-func"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-periodindexresamplergroupby-apply"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.apply`](../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-apply)

- [ ] <a id="api-typing-periodindexresamplergroupby-apply-func"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.apply(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-periodindexresamplergroupby-pipe"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.pipe`](../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-pipe)

- [ ] <a id="api-typing-periodindexresamplergroupby-pipe-func"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.pipe(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-periodindexresamplergroupby-transform"></a>

## [`pandas.api.typing.PeriodIndexResamplerGroupBy.transform`](../objects/api.typing/PeriodIndexResamplerGroupBy.md#api-typing-periodindexresamplergroupby-transform)

- [ ] <a id="api-typing-periodindexresamplergroupby-transform-arg"></a>`pandas.api.typing.PeriodIndexResamplerGroupBy.transform(arg=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-resampler-agg"></a>

## [`pandas.api.typing.Resampler.agg`](../objects/api.typing/Resampler.md#api-typing-resampler-agg)

- [ ] <a id="api-typing-resampler-agg-func"></a>`pandas.api.typing.Resampler.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-resampler-aggregate"></a>

## [`pandas.api.typing.Resampler.aggregate`](../reference/resampling.md#api-typing-resampler-aggregate)

- [ ] <a id="api-typing-resampler-aggregate-func"></a>`pandas.api.typing.Resampler.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-resampler-apply"></a>

## [`pandas.api.typing.Resampler.apply`](../reference/resampling.md#api-typing-resampler-apply)

- [ ] <a id="api-typing-resampler-apply-func"></a>`pandas.api.typing.Resampler.apply(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-resampler-pipe"></a>

## [`pandas.api.typing.Resampler.pipe`](../reference/resampling.md#api-typing-resampler-pipe)

- [ ] <a id="api-typing-resampler-pipe-func"></a>`pandas.api.typing.Resampler.pipe(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-resampler-transform"></a>

## [`pandas.api.typing.Resampler.transform`](../reference/resampling.md#api-typing-resampler-transform)

- [ ] <a id="api-typing-resampler-transform-arg"></a>`pandas.api.typing.Resampler.transform(arg=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-rolling-agg"></a>

## [`pandas.api.typing.Rolling.agg`](../objects/api.typing/Rolling.md#api-typing-rolling-agg)

- [ ] <a id="api-typing-rolling-agg-func"></a>`pandas.api.typing.Rolling.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-rolling-aggregate"></a>

## [`pandas.api.typing.Rolling.aggregate`](../reference/window.md#api-typing-rolling-aggregate)

- [ ] <a id="api-typing-rolling-aggregate-func"></a>`pandas.api.typing.Rolling.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-rolling-apply"></a>

## [`pandas.api.typing.Rolling.apply`](../reference/window.md#api-typing-rolling-apply)

- [ ] <a id="api-typing-rolling-apply-func"></a>`pandas.api.typing.Rolling.apply(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-rolling-pipe"></a>

## [`pandas.api.typing.Rolling.pipe`](../reference/window.md#api-typing-rolling-pipe)

- [ ] <a id="api-typing-rolling-pipe-func"></a>`pandas.api.typing.Rolling.pipe(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-rollinggroupby-agg"></a>

## [`pandas.api.typing.RollingGroupBy.agg`](../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-agg)

- [ ] <a id="api-typing-rollinggroupby-agg-func"></a>`pandas.api.typing.RollingGroupBy.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-rollinggroupby-aggregate"></a>

## [`pandas.api.typing.RollingGroupBy.aggregate`](../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-aggregate)

- [ ] <a id="api-typing-rollinggroupby-aggregate-func"></a>`pandas.api.typing.RollingGroupBy.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-rollinggroupby-apply"></a>

## [`pandas.api.typing.RollingGroupBy.apply`](../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-apply)

- [ ] <a id="api-typing-rollinggroupby-apply-func"></a>`pandas.api.typing.RollingGroupBy.apply(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-rollinggroupby-pipe"></a>

## [`pandas.api.typing.RollingGroupBy.pipe`](../objects/api.typing/RollingGroupBy.md#api-typing-rollinggroupby-pipe)

- [ ] <a id="api-typing-rollinggroupby-pipe-func"></a>`pandas.api.typing.RollingGroupBy.pipe(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-seriesgroupby-agg"></a>

## [`pandas.api.typing.SeriesGroupBy.agg`](../reference/groupby.md#api-typing-seriesgroupby-agg)

- [ ] <a id="api-typing-seriesgroupby-agg-func"></a>`pandas.api.typing.SeriesGroupBy.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-seriesgroupby-aggregate"></a>

## [`pandas.api.typing.SeriesGroupBy.aggregate`](../reference/groupby.md#api-typing-seriesgroupby-aggregate)

- [ ] <a id="api-typing-seriesgroupby-aggregate-func"></a>`pandas.api.typing.SeriesGroupBy.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-seriesgroupby-apply"></a>

## [`pandas.api.typing.SeriesGroupBy.apply`](../reference/groupby.md#api-typing-seriesgroupby-apply)

- [ ] <a id="api-typing-seriesgroupby-apply-func"></a>`pandas.api.typing.SeriesGroupBy.apply(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-seriesgroupby-filter"></a>

## [`pandas.api.typing.SeriesGroupBy.filter`](../reference/groupby.md#api-typing-seriesgroupby-filter)

- [ ] <a id="api-typing-seriesgroupby-filter-func"></a>`pandas.api.typing.SeriesGroupBy.filter(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-seriesgroupby-hist"></a>

## [`pandas.api.typing.SeriesGroupBy.hist`](../reference/groupby.md#api-typing-seriesgroupby-hist)

- [ ] <a id="api-typing-seriesgroupby-hist-backend"></a>`pandas.api.typing.SeriesGroupBy.hist(backend=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-api-typing-seriesgroupby-pipe"></a>

## [`pandas.api.typing.SeriesGroupBy.pipe`](../reference/groupby.md#api-typing-seriesgroupby-pipe)

- [ ] <a id="api-typing-seriesgroupby-pipe-func"></a>`pandas.api.typing.SeriesGroupBy.pipe(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-seriesgroupby-transform"></a>

## [`pandas.api.typing.SeriesGroupBy.transform`](../reference/groupby.md#api-typing-seriesgroupby-transform)

- [ ] <a id="api-typing-seriesgroupby-transform-func"></a>`pandas.api.typing.SeriesGroupBy.transform(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-agg"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.agg`](../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-agg)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-agg-func"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-aggregate"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.aggregate`](../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-aggregate)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-aggregate-func"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-apply"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.apply`](../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-apply)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-apply-func"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.apply(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-pipe"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.pipe`](../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-pipe)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-pipe-func"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.pipe(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-timedeltaindexresamplergroupby-transform"></a>

## [`pandas.api.typing.TimedeltaIndexResamplerGroupBy.transform`](../objects/api.typing/TimedeltaIndexResamplerGroupBy.md#api-typing-timedeltaindexresamplergroupby-transform)

- [ ] <a id="api-typing-timedeltaindexresamplergroupby-transform-arg"></a>`pandas.api.typing.TimedeltaIndexResamplerGroupBy.transform(arg=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-window-agg"></a>

## [`pandas.api.typing.Window.agg`](../objects/api.typing/Window.md#api-typing-window-agg)

- [ ] <a id="api-typing-window-agg-func"></a>`pandas.api.typing.Window.agg(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-api-typing-window-aggregate"></a>

## [`pandas.api.typing.Window.aggregate`](../objects/api.typing/Window.md#api-typing-window-aggregate)

- [ ] <a id="api-typing-window-aggregate-func"></a>`pandas.api.typing.Window.aggregate(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-arrays-arrowextensionarray-map"></a>

## [`pandas.arrays.ArrowExtensionArray.map`](../objects/arrays/ArrowExtensionArray.md#arrays-arrowextensionarray-map)

- [ ] <a id="arrays-arrowextensionarray-map-mapper"></a>`pandas.arrays.ArrowExtensionArray.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-arrays-arrowstringarray-map"></a>

## [`pandas.arrays.ArrowStringArray.map`](../objects/arrays/ArrowStringArray.md#arrays-arrowstringarray-map)

- [ ] <a id="arrays-arrowstringarray-map-mapper"></a>`pandas.arrays.ArrowStringArray.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-arrays-booleanarray-map"></a>

## [`pandas.arrays.BooleanArray.map`](../objects/arrays/BooleanArray.md#arrays-booleanarray-map)

- [ ] <a id="arrays-booleanarray-map-mapper"></a>`pandas.arrays.BooleanArray.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-arrays-datetimearray-map"></a>

## [`pandas.arrays.DatetimeArray.map`](../objects/arrays/DatetimeArray.md#arrays-datetimearray-map)

- [ ] <a id="arrays-datetimearray-map-mapper"></a>`pandas.arrays.DatetimeArray.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-arrays-floatingarray-map"></a>

## [`pandas.arrays.FloatingArray.map`](../objects/arrays/FloatingArray.md#arrays-floatingarray-map)

- [ ] <a id="arrays-floatingarray-map-mapper"></a>`pandas.arrays.FloatingArray.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-arrays-integerarray-map"></a>

## [`pandas.arrays.IntegerArray.map`](../objects/arrays/IntegerArray.md#arrays-integerarray-map)

- [ ] <a id="arrays-integerarray-map-mapper"></a>`pandas.arrays.IntegerArray.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-arrays-intervalarray-map"></a>

## [`pandas.arrays.IntervalArray.map`](../objects/arrays/IntervalArray.md#arrays-intervalarray-map)

- [ ] <a id="arrays-intervalarray-map-mapper"></a>`pandas.arrays.IntervalArray.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-arrays-numpyextensionarray-map"></a>

## [`pandas.arrays.NumpyExtensionArray.map`](../objects/arrays/NumpyExtensionArray.md#arrays-numpyextensionarray-map)

- [ ] <a id="arrays-numpyextensionarray-map-mapper"></a>`pandas.arrays.NumpyExtensionArray.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-arrays-periodarray-map"></a>

## [`pandas.arrays.PeriodArray.map`](../objects/arrays/PeriodArray.md#arrays-periodarray-map)

- [ ] <a id="arrays-periodarray-map-mapper"></a>`pandas.arrays.PeriodArray.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-arrays-sparsearray-map"></a>

## [`pandas.arrays.SparseArray.map`](../objects/arrays/SparseArray.md#arrays-sparsearray-map)

- [ ] <a id="arrays-sparsearray-map-mapper"></a>`pandas.arrays.SparseArray.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-arrays-stringarray-map"></a>

## [`pandas.arrays.StringArray.map`](../objects/arrays/StringArray.md#arrays-stringarray-map)

- [ ] <a id="arrays-stringarray-map-mapper"></a>`pandas.arrays.StringArray.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-arrays-timedeltaarray-map"></a>

## [`pandas.arrays.TimedeltaArray.map`](../objects/arrays/TimedeltaArray.md#arrays-timedeltaarray-map)

- [ ] <a id="arrays-timedeltaarray-map-mapper"></a>`pandas.arrays.TimedeltaArray.map(mapper=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-crosstab"></a>

## [`pandas.crosstab`](../reference/general_functions.md#crosstab)

- [ ] <a id="crosstab-aggfunc"></a>`pandas.crosstab(aggfunc=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-io-api-read-csv"></a>

## [`pandas.io.api.read_csv`](../modules/pandas.io.api.md#io-api-read-csv)

- [ ] <a id="io-api-read-csv-converters"></a>`pandas.io.api.read_csv(converters=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="io-api-read-csv-on-bad-lines"></a>`pandas.io.api.read_csv(on_bad_lines=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="io-api-read-csv-skiprows"></a>`pandas.io.api.read_csv(skiprows=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.
- [ ] <a id="io-api-read-csv-usecols"></a>`pandas.io.api.read_csv(usecols=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-io-api-read-excel"></a>

## [`pandas.io.api.read_excel`](../modules/pandas.io.api.md#io-api-read-excel)

- [ ] <a id="io-api-read-excel-skiprows"></a>`pandas.io.api.read_excel(skiprows=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.
- [ ] <a id="io-api-read-excel-usecols"></a>`pandas.io.api.read_excel(usecols=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-io-api-read-table"></a>

## [`pandas.io.api.read_table`](../modules/pandas.io.api.md#io-api-read-table)

- [ ] <a id="io-api-read-table-converters"></a>`pandas.io.api.read_table(converters=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="io-api-read-table-on-bad-lines"></a>`pandas.io.api.read_table(on_bad_lines=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="io-api-read-table-skiprows"></a>`pandas.io.api.read_table(skiprows=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.
- [ ] <a id="io-api-read-table-usecols"></a>`pandas.io.api.read_table(usecols=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-io-excel-read-excel"></a>

## [`pandas.io.excel.read_excel`](../modules/pandas.io.excel.md#io-excel-read-excel)

- [ ] <a id="io-excel-read-excel-skiprows"></a>`pandas.io.excel.read_excel(skiprows=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.
- [ ] <a id="io-excel-read-excel-usecols"></a>`pandas.io.excel.read_excel(usecols=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-io-formats-excel-cssexcelcell"></a>

## [`pandas.io.formats.excel.CssExcelCell`](../modules/pandas.io.formats.excel.md#io-formats-excel-cssexcelcell)

- [ ] <a id="io-formats-excel-cssexcelcell-css-converter"></a>`pandas.io.formats.excel.CssExcelCell(css_converter=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-io-formats-excel-excelformatter"></a>

## [`pandas.io.formats.excel.ExcelFormatter`](../modules/pandas.io.formats.excel.md#io-formats-excel-excelformatter)

- [ ] <a id="io-formats-excel-excelformatter-style-converter"></a>`pandas.io.formats.excel.ExcelFormatter(style_converter=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-io-formats-format-format-array"></a>

## [`pandas.io.formats.format.format_array`](../modules/pandas.io.formats.format.md#io-formats-format-format-array)

- [ ] <a id="io-formats-format-format-array-fallback-formatter"></a>`pandas.io.formats.format.format_array(fallback_formatter=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="io-formats-format-format-array-formatter"></a>`pandas.io.formats.format.format_array(formatter=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-io-formats-printing-format-object-summary"></a>

## [`pandas.io.formats.printing.format_object_summary`](../modules/pandas.io.formats.printing.md#io-formats-printing-format-object-summary)

- [ ] <a id="io-formats-printing-format-object-summary-formatter"></a>`pandas.io.formats.printing.format_object_summary(formatter=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-io-formats-style-styler"></a>

## [`pandas.io.formats.style.Styler`](../reference/style.md#io-formats-style-styler)

- [ ] <a id="io-formats-style-styler-formatter"></a>`pandas.io.formats.style.Styler(formatter=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-io-formats-style-styler-apply"></a>

## [`pandas.io.formats.style.Styler.apply`](../reference/style.md#io-formats-style-styler-apply)

- [ ] <a id="io-formats-style-styler-apply-func"></a>`pandas.io.formats.style.Styler.apply(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-io-formats-style-styler-apply-index"></a>

## [`pandas.io.formats.style.Styler.apply_index`](../reference/style.md#io-formats-style-styler-apply-index)

- [ ] <a id="io-formats-style-styler-apply-index-func"></a>`pandas.io.formats.style.Styler.apply_index(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-io-formats-style-styler-bar"></a>

## [`pandas.io.formats.style.Styler.bar`](../reference/style.md#io-formats-style-styler-bar)

- [ ] <a id="io-formats-style-styler-bar-align"></a>`pandas.io.formats.style.Styler.bar(align=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-io-formats-style-styler-format"></a>

## [`pandas.io.formats.style.Styler.format`](../reference/style.md#io-formats-style-styler-format)

- [ ] <a id="io-formats-style-styler-format-formatter"></a>`pandas.io.formats.style.Styler.format(formatter=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-io-formats-style-styler-format-index"></a>

## [`pandas.io.formats.style.Styler.format_index`](../reference/style.md#io-formats-style-styler-format-index)

- [ ] <a id="io-formats-style-styler-format-index-formatter"></a>`pandas.io.formats.style.Styler.format_index(formatter=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-io-formats-style-styler-format-index-names"></a>

## [`pandas.io.formats.style.Styler.format_index_names`](../reference/style.md#io-formats-style-styler-format-index-names)

- [ ] <a id="io-formats-style-styler-format-index-names-formatter"></a>`pandas.io.formats.style.Styler.format_index_names(formatter=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-io-formats-style-styler-map"></a>

## [`pandas.io.formats.style.Styler.map`](../reference/style.md#io-formats-style-styler-map)

- [ ] <a id="io-formats-style-styler-map-func"></a>`pandas.io.formats.style.Styler.map(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-io-formats-style-styler-map-index"></a>

## [`pandas.io.formats.style.Styler.map_index`](../reference/style.md#io-formats-style-styler-map-index)

- [ ] <a id="io-formats-style-styler-map-index-func"></a>`pandas.io.formats.style.Styler.map_index(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-io-formats-style-styler-pipe"></a>

## [`pandas.io.formats.style.Styler.pipe`](../reference/style.md#io-formats-style-styler-pipe)

- [ ] <a id="io-formats-style-styler-pipe-func"></a>`pandas.io.formats.style.Styler.pipe(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-io-json-to-json"></a>

## [`pandas.io.json.to_json`](../modules/pandas.io.json.md#io-json-to-json)

- [ ] <a id="io-json-to-json-default-handler"></a>`pandas.io.json.to_json(default_handler=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-io-parsers-base-parser-evaluate-callable-usecols"></a>

## [`pandas.io.parsers.base_parser.evaluate_callable_usecols`](../modules/pandas.io.parsers.base_parser.md#io-parsers-base-parser-evaluate-callable-usecols)

- [ ] <a id="io-parsers-base-parser-evaluate-callable-usecols-usecols"></a>`pandas.io.parsers.base_parser.evaluate_callable_usecols(usecols=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-io-parsers-c-parser-wrapper-evaluate-callable-usecols"></a>

## [`pandas.io.parsers.c_parser_wrapper.evaluate_callable_usecols`](../modules/pandas.io.parsers.c_parser_wrapper.md#io-parsers-c-parser-wrapper-evaluate-callable-usecols)

- [ ] <a id="io-parsers-c-parser-wrapper-evaluate-callable-usecols-usecols"></a>`pandas.io.parsers.c_parser_wrapper.evaluate_callable_usecols(usecols=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-io-parsers-python-parser-evaluate-callable-usecols"></a>

## [`pandas.io.parsers.python_parser.evaluate_callable_usecols`](../modules/pandas.io.parsers.python_parser.md#io-parsers-python-parser-evaluate-callable-usecols)

- [ ] <a id="io-parsers-python-parser-evaluate-callable-usecols-usecols"></a>`pandas.io.parsers.python_parser.evaluate_callable_usecols(usecols=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-io-parsers-read-csv"></a>

## [`pandas.io.parsers.read_csv`](../modules/pandas.io.parsers.md#io-parsers-read-csv)

- [ ] <a id="io-parsers-read-csv-converters"></a>`pandas.io.parsers.read_csv(converters=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="io-parsers-read-csv-on-bad-lines"></a>`pandas.io.parsers.read_csv(on_bad_lines=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="io-parsers-read-csv-skiprows"></a>`pandas.io.parsers.read_csv(skiprows=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.
- [ ] <a id="io-parsers-read-csv-usecols"></a>`pandas.io.parsers.read_csv(usecols=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-io-parsers-read-table"></a>

## [`pandas.io.parsers.read_table`](../modules/pandas.io.parsers.md#io-parsers-read-table)

- [ ] <a id="io-parsers-read-table-converters"></a>`pandas.io.parsers.read_table(converters=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="io-parsers-read-table-on-bad-lines"></a>`pandas.io.parsers.read_table(on_bad_lines=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="io-parsers-read-table-skiprows"></a>`pandas.io.parsers.read_table(skiprows=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.
- [ ] <a id="io-parsers-read-table-usecols"></a>`pandas.io.parsers.read_table(usecols=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-io-pytables-tableiterator"></a>

## [`pandas.io.pytables.TableIterator`](../modules/pandas.io.pytables.md#io-pytables-tableiterator)

- [ ] <a id="io-pytables-tableiterator-func"></a>`pandas.io.pytables.TableIterator(func=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-io-sql-sqltable-insert"></a>

## [`pandas.io.sql.SQLTable.insert`](../objects/io.sql/SQLTable.md#io-sql-sqltable-insert)

- [ ] <a id="io-sql-sqltable-insert-method"></a>`pandas.io.sql.SQLTable.insert(method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-io-sql-to-sql"></a>

## [`pandas.io.sql.to_sql`](../modules/pandas.io.sql.md#io-sql-to-sql)

- [ ] <a id="io-sql-to-sql-method"></a>`pandas.io.sql.to_sql(method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-pivot-table"></a>

## [`pandas.pivot_table`](../reference/general_functions.md#pivot-table)

- [ ] <a id="pivot-table-aggfunc"></a>`pandas.pivot_table(aggfunc=...)` Trace the objects passed to the callback. Check scalar, labeled and ragged returns and exception propagation.

<a id="section-pandas-plotting-plotaccessor-density"></a>

## [`pandas.plotting.PlotAccessor.density`](../objects/plotting/PlotAccessor.md#plotting-plotaccessor-density)

- [ ] <a id="plotting-plotaccessor-density-bw-method"></a>`pandas.plotting.PlotAccessor.density(bw_method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-plotting-plotaccessor-hexbin"></a>

## [`pandas.plotting.PlotAccessor.hexbin`](../objects/plotting/PlotAccessor.md#plotting-plotaccessor-hexbin)

- [ ] <a id="plotting-plotaccessor-hexbin-reduce-c-function"></a>`pandas.plotting.PlotAccessor.hexbin(reduce_C_function=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-plotting-plotaccessor-kde"></a>

## [`pandas.plotting.PlotAccessor.kde`](../objects/plotting/PlotAccessor.md#plotting-plotaccessor-kde)

- [ ] <a id="plotting-plotaccessor-kde-bw-method"></a>`pandas.plotting.PlotAccessor.kde(bw_method=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.

<a id="section-pandas-read-csv"></a>

## [`pandas.read_csv`](../reference/io.md#read-csv)

- [ ] <a id="read-csv-converters"></a>`pandas.read_csv(converters=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="read-csv-on-bad-lines"></a>`pandas.read_csv(on_bad_lines=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="read-csv-skiprows"></a>`pandas.read_csv(skiprows=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.
- [ ] <a id="read-csv-usecols"></a>`pandas.read_csv(usecols=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-read-excel"></a>

## [`pandas.read_excel`](../reference/io.md#read-excel)

- [ ] <a id="read-excel-skiprows"></a>`pandas.read_excel(skiprows=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.
- [ ] <a id="read-excel-usecols"></a>`pandas.read_excel(usecols=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-read-table"></a>

## [`pandas.read_table`](../reference/io.md#read-table)

- [ ] <a id="read-table-converters"></a>`pandas.read_table(converters=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="read-table-on-bad-lines"></a>`pandas.read_table(on_bad_lines=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
- [ ] <a id="read-table-skiprows"></a>`pandas.read_table(skiprows=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.
- [ ] <a id="read-table-usecols"></a>`pandas.read_table(usecols=...)` Record whether the callback sees labels, positions or values. Check repeated keys, missing input and alignment.

<a id="section-pandas-tseries-holiday-holiday"></a>

## [`pandas.tseries.holiday.Holiday`](../reference/offset_frequency.md#tseries-holiday-holiday)

- [ ] <a id="tseries-holiday-holiday-observance"></a>`pandas.tseries.holiday.Holiday(observance=...)` Record callback arguments, order, labels and return shape. Try an empty input, an incompatible result and a raised exception.
