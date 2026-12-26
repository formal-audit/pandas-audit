# Parameter choices for General functions

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[api.interchange.from_dataframe](#section-pandas-api-interchange-from-dataframe) · [api.typing.Expression](#section-pandas-api-typing-expression) · [bdate_range](#section-pandas-bdate-range) · [concat](#section-pandas-concat) · [crosstab](#section-pandas-crosstab) · [cut](#section-pandas-cut) · [date_range](#section-pandas-date-range) · [eval](#section-pandas-eval) · [factorize](#section-pandas-factorize) · [get_dummies](#section-pandas-get-dummies) · [interval_range](#section-pandas-interval-range) · [isna](#section-pandas-isna) · [lreshape](#section-pandas-lreshape) · [melt](#section-pandas-melt) · [merge](#section-pandas-merge) · [merge_asof](#section-pandas-merge-asof) · [merge_ordered](#section-pandas-merge-ordered) · [notna](#section-pandas-notna) · [pivot_table](#section-pandas-pivot-table) · [qcut](#section-pandas-qcut) · [timedelta_range](#section-pandas-timedelta-range) · [to_datetime](#section-pandas-to-datetime) · [to_numeric](#section-pandas-to-numeric) · [to_timedelta](#section-pandas-to-timedelta) · [tseries.api.guess_datetime_format](#section-pandas-tseries-api-guess-datetime-format) · [util.hash_array](#section-pandas-util-hash-array) · [util.hash_pandas_object](#section-pandas-util-hash-pandas-object)

<a id="section-pandas-api-interchange-from-dataframe"></a>

## [`pandas.api.interchange.from_dataframe`](../../reference/general_functions.md#api-interchange-from-dataframe)

- [ ] <a id="api-interchange-from-dataframe-allow-copy-false"></a>`pandas.api.interchange.from_dataframe(allow_copy=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-interchange-from-dataframe-allow-copy-true"></a>`pandas.api.interchange.from_dataframe(allow_copy=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-api-typing-expression"></a>

## [`pandas.api.typing.Expression`](../../reference/general_functions.md#api-typing-expression)

- [ ] <a id="api-typing-expression-needs-parenthese-false"></a>`pandas.api.typing.Expression(needs_parenthese=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-typing-expression-needs-parenthese-true"></a>`pandas.api.typing.Expression(needs_parenthese=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-bdate-range"></a>

## [`pandas.bdate_range`](../../reference/general_functions.md#bdate-range)

- [ ] <a id="bdate-range-inclusive-both"></a>`pandas.bdate_range(inclusive='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="bdate-range-inclusive-left"></a>`pandas.bdate_range(inclusive='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="bdate-range-inclusive-neither"></a>`pandas.bdate_range(inclusive='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="bdate-range-inclusive-right"></a>`pandas.bdate_range(inclusive='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="bdate-range-normalize-false"></a>`pandas.bdate_range(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. annotation, boolean default, manual
- [ ] <a id="bdate-range-normalize-true"></a>`pandas.bdate_range(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. annotation, boolean default, manual

<a id="section-pandas-concat"></a>

## [`pandas.concat`](../../reference/general_functions.md#concat)

- [ ] <a id="concat-axis-columns"></a>`pandas.concat(axis='columns')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="concat-axis-index"></a>`pandas.concat(axis='index')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration, manual
- [ ] <a id="concat-axis-rows"></a>`pandas.concat(axis='rows')` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. annotation, declaration
- [ ] <a id="concat-axis-0"></a>`pandas.concat(axis=0)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. declaration
- [ ] <a id="concat-axis-1"></a>`pandas.concat(axis=1)` Use a nonsquare object with disjoint row and column labels. Compare named and positional axes and check the surviving labels. declaration
- [ ] <a id="concat-copy-false"></a>`pandas.concat(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, declaration, manual
- [ ] <a id="concat-copy-true"></a>`pandas.concat(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, declaration, manual
- [ ] <a id="concat-ignore-index-false"></a>`pandas.concat(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="concat-ignore-index-true"></a>`pandas.concat(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, declaration, manual
- [ ] <a id="concat-join-inner"></a>`pandas.concat(join='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual
- [ ] <a id="concat-join-outer"></a>`pandas.concat(join='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. docstring, manual
- [ ] <a id="concat-sort-false"></a>`pandas.concat(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, declaration, manual
- [ ] <a id="concat-sort-true"></a>`pandas.concat(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, declaration, manual
- [ ] <a id="concat-union-categories-false"></a>`pandas.concat(union_categories=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="concat-union-categories-true"></a>`pandas.concat(union_categories=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="concat-verify-integrity-false"></a>`pandas.concat(verify_integrity=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="concat-verify-integrity-true"></a>`pandas.concat(verify_integrity=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual

<a id="section-pandas-crosstab"></a>

## [`pandas.crosstab`](../../reference/general_functions.md#crosstab)

- [ ] <a id="crosstab-dropna-false"></a>`pandas.crosstab(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="crosstab-dropna-true"></a>`pandas.crosstab(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="crosstab-margins-false"></a>`pandas.crosstab(margins=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="crosstab-margins-true"></a>`pandas.crosstab(margins=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="crosstab-normalize-all"></a>`pandas.crosstab(normalize='all')` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, manual
- [ ] <a id="crosstab-normalize-columns"></a>`pandas.crosstab(normalize='columns')` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, manual
- [ ] <a id="crosstab-normalize-index"></a>`pandas.crosstab(normalize='index')` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, manual
- [ ] <a id="crosstab-normalize-0"></a>`pandas.crosstab(normalize=0)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, manual
- [ ] <a id="crosstab-normalize-1"></a>`pandas.crosstab(normalize=1)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, manual
- [ ] <a id="crosstab-normalize-false"></a>`pandas.crosstab(normalize=False)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default, manual
- [ ] <a id="crosstab-normalize-true"></a>`pandas.crosstab(normalize=True)` Compute the denominator explicitly, including missing keys and empty categories. Check margins and sums. annotation, boolean default, manual

<a id="section-pandas-cut"></a>

## [`pandas.cut`](../../reference/general_functions.md#cut)

- [ ] <a id="cut-duplicates-drop"></a>`pandas.cut(duplicates='drop')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="cut-duplicates-raise"></a>`pandas.cut(duplicates='raise')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="cut-include-lowest-false"></a>`pandas.cut(include_lowest=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="cut-include-lowest-true"></a>`pandas.cut(include_lowest=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="cut-ordered-false"></a>`pandas.cut(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="cut-ordered-true"></a>`pandas.cut(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="cut-retbins-false"></a>`pandas.cut(retbins=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual · [Trials](../trials.csv)
- [ ] <a id="cut-retbins-true"></a>`pandas.cut(retbins=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual · [Trials](../trials.csv)
- [ ] <a id="cut-right-false"></a>`pandas.cut(right=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="cut-right-true"></a>`pandas.cut(right=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-date-range"></a>

## [`pandas.date_range`](../../reference/general_functions.md#date-range)

- [ ] <a id="date-range-ambiguous-nat"></a>`pandas.date_range(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="date-range-ambiguous-infer"></a>`pandas.date_range(ambiguous='infer')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="date-range-ambiguous-raise"></a>`pandas.date_range(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="date-range-ambiguous-false"></a>`pandas.date_range(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="date-range-ambiguous-true"></a>`pandas.date_range(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation
- [ ] <a id="date-range-inclusive-both"></a>`pandas.date_range(inclusive='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="date-range-inclusive-left"></a>`pandas.date_range(inclusive='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="date-range-inclusive-neither"></a>`pandas.date_range(inclusive='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="date-range-inclusive-right"></a>`pandas.date_range(inclusive='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="date-range-nonexistent-nat"></a>`pandas.date_range(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="date-range-nonexistent-raise"></a>`pandas.date_range(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual list
- [ ] <a id="date-range-nonexistent-shift-backward"></a>`pandas.date_range(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="date-range-nonexistent-shift-forward"></a>`pandas.date_range(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. annotation, manual, manual list
- [ ] <a id="date-range-normalize-false"></a>`pandas.date_range(normalize=False)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. annotation, boolean default, manual
- [ ] <a id="date-range-normalize-true"></a>`pandas.date_range(normalize=True)` Check the normalization rule on empty data, missing values and a nontrivial scale or timezone. annotation, boolean default, manual
- [ ] <a id="date-range-unit-ms"></a>`pandas.date_range(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="date-range-unit-ns"></a>`pandas.date_range(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="date-range-unit-s"></a>`pandas.date_range(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="date-range-unit-us"></a>`pandas.date_range(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="date-range-unit-none"></a>`pandas.date_range(unit=None)` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual

<a id="section-pandas-eval"></a>

## [`pandas.eval`](../../reference/general_functions.md#eval)

- [ ] <a id="eval-engine-numexpr"></a>`pandas.eval(engine='numexpr')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. docstring, expression registry, manual, manual list
- [ ] <a id="eval-engine-python"></a>`pandas.eval(engine='python')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. docstring, expression registry, manual, manual list
- [ ] <a id="eval-engine-none"></a>`pandas.eval(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, engine selection
- [ ] <a id="eval-inplace-false"></a>`pandas.eval(inplace=False)` Check return value, parent and view after a successful operation and after a failure. annotation, manual
- [ ] <a id="eval-inplace-true"></a>`pandas.eval(inplace=True)` Check return value, parent and view after a successful operation and after a failure. annotation, manual
- [ ] <a id="eval-parser-pandas"></a>`pandas.eval(parser='pandas')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, expression registry, manual
- [ ] <a id="eval-parser-python"></a>`pandas.eval(parser='python')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, expression registry, manual

<a id="section-pandas-factorize"></a>

## [`pandas.factorize`](../../reference/general_functions.md#factorize)

- [ ] <a id="factorize-sort-false"></a>`pandas.factorize(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="factorize-sort-true"></a>`pandas.factorize(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="factorize-use-na-sentinel-false"></a>`pandas.factorize(use_na_sentinel=False)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default, manual
- [ ] <a id="factorize-use-na-sentinel-true"></a>`pandas.factorize(use_na_sentinel=True)` Decode every code back to its source value and check whether missing values occur in the uniques. annotation, boolean default, manual

<a id="section-pandas-get-dummies"></a>

## [`pandas.get_dummies`](../../reference/general_functions.md#get-dummies)

- [ ] <a id="get-dummies-drop-first-false"></a>`pandas.get_dummies(drop_first=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="get-dummies-drop-first-true"></a>`pandas.get_dummies(drop_first=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="get-dummies-dummy-na-false"></a>`pandas.get_dummies(dummy_na=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="get-dummies-dummy-na-true"></a>`pandas.get_dummies(dummy_na=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="get-dummies-sparse-false"></a>`pandas.get_dummies(sparse=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="get-dummies-sparse-true"></a>`pandas.get_dummies(sparse=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-interval-range"></a>

## [`pandas.interval_range`](../../reference/general_functions.md#interval-range)

- [ ] <a id="interval-range-closed-both"></a>`pandas.interval_range(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="interval-range-closed-left"></a>`pandas.interval_range(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="interval-range-closed-neither"></a>`pandas.interval_range(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual
- [ ] <a id="interval-range-closed-right"></a>`pandas.interval_range(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation, manual

<a id="section-pandas-isna"></a>

## [`pandas.isna`](../../reference/general_functions.md#isna)

- [ ] <a id="isna-obj-false"></a>`pandas.isna(obj=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="isna-obj-true"></a>`pandas.isna(obj=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-lreshape"></a>

## [`pandas.lreshape`](../../reference/general_functions.md#lreshape)

- [ ] <a id="lreshape-dropna-false"></a>`pandas.lreshape(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="lreshape-dropna-true"></a>`pandas.lreshape(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual

<a id="section-pandas-melt"></a>

## [`pandas.melt`](../../reference/general_functions.md#melt)

- [ ] <a id="melt-ignore-index-false"></a>`pandas.melt(ignore_index=False)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, manual
- [ ] <a id="melt-ignore-index-true"></a>`pandas.melt(ignore_index=True)` Check resulting labels against the original order and the expected range, including empty partitions. annotation, boolean default, manual

<a id="section-pandas-merge"></a>

## [`pandas.merge`](../../reference/general_functions.md#merge)

- [ ] <a id="merge-copy-false"></a>`pandas.merge(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="merge-copy-true"></a>`pandas.merge(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. annotation, manual
- [ ] <a id="merge-how-cross"></a>`pandas.merge(how='cross')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual · [Trials](../trials.csv)
- [ ] <a id="merge-how-inner"></a>`pandas.merge(how='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual · [Trials](../trials.csv)
- [ ] <a id="merge-how-left"></a>`pandas.merge(how='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual · [Trials](../trials.csv)
- [ ] <a id="merge-how-left-anti"></a>`pandas.merge(how='left_anti')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual · [Trials](../trials.csv)
- [ ] <a id="merge-how-outer"></a>`pandas.merge(how='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual · [Trials](../trials.csv)
- [ ] <a id="merge-how-right"></a>`pandas.merge(how='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual · [Trials](../trials.csv)
- [ ] <a id="merge-how-right-anti"></a>`pandas.merge(how='right_anti')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual · [Trials](../trials.csv)
- [ ] <a id="merge-indicator-false"></a>`pandas.merge(indicator=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="merge-indicator-true"></a>`pandas.merge(indicator=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="merge-left-index-false"></a>`pandas.merge(left_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="merge-left-index-true"></a>`pandas.merge(left_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="merge-right-index-false"></a>`pandas.merge(right_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="merge-right-index-true"></a>`pandas.merge(right_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="merge-sort-false"></a>`pandas.merge(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="merge-sort-true"></a>`pandas.merge(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="merge-validate-1-1"></a>`pandas.merge(validate='1:1')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. manual list · [Trials](../trials.csv)
- [ ] <a id="merge-validate-1-m"></a>`pandas.merge(validate='1:m')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. manual list · [Trials](../trials.csv)
- [ ] <a id="merge-validate-m-1"></a>`pandas.merge(validate='m:1')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. manual list · [Trials](../trials.csv)
- [ ] <a id="merge-validate-m-m"></a>`pandas.merge(validate='m:m')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. manual list · [Trials](../trials.csv)
- [ ] <a id="merge-validate-many-to-many"></a>`pandas.merge(validate='many_to_many')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. manual list · [Trials](../trials.csv)
- [ ] <a id="merge-validate-many-to-one"></a>`pandas.merge(validate='many_to_one')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. manual list · [Trials](../trials.csv)
- [ ] <a id="merge-validate-one-to-many"></a>`pandas.merge(validate='one_to_many')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. manual list · [Trials](../trials.csv)
- [ ] <a id="merge-validate-one-to-one"></a>`pandas.merge(validate='one_to_one')` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. manual list · [Trials](../trials.csv)
- [ ] <a id="merge-validate-none"></a>`pandas.merge(validate=None)` Try each side with unique and repeated keys. Check cardinality after type conversion and missing-key matching. annotation

<a id="section-pandas-merge-asof"></a>

## [`pandas.merge_asof`](../../reference/general_functions.md#merge-asof)

- [ ] <a id="merge-asof-allow-exact-matches-false"></a>`pandas.merge_asof(allow_exact_matches=False)` Enumerate sorted candidates within tolerance. Check equal keys, equidistant matches and absent groups. annotation, boolean default, manual
- [ ] <a id="merge-asof-allow-exact-matches-true"></a>`pandas.merge_asof(allow_exact_matches=True)` Enumerate sorted candidates within tolerance. Check equal keys, equidistant matches and absent groups. annotation, boolean default, manual
- [ ] <a id="merge-asof-direction-backward"></a>`pandas.merge_asof(direction='backward')` Enumerate sorted candidates within tolerance. Check equal keys, equidistant matches and absent groups. docstring, manual · [Trials](../trials.csv)
- [ ] <a id="merge-asof-direction-forward"></a>`pandas.merge_asof(direction='forward')` Enumerate sorted candidates within tolerance. Check equal keys, equidistant matches and absent groups. docstring, manual · [Trials](../trials.csv)
- [ ] <a id="merge-asof-direction-nearest"></a>`pandas.merge_asof(direction='nearest')` Enumerate sorted candidates within tolerance. Check equal keys, equidistant matches and absent groups. docstring, manual · [Trials](../trials.csv)
- [ ] <a id="merge-asof-left-index-false"></a>`pandas.merge_asof(left_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="merge-asof-left-index-true"></a>`pandas.merge_asof(left_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="merge-asof-right-index-false"></a>`pandas.merge_asof(right_index=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="merge-asof-right-index-true"></a>`pandas.merge_asof(right_index=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-merge-ordered"></a>

## [`pandas.merge_ordered`](../../reference/general_functions.md#merge-ordered)

- [ ] <a id="merge-ordered-fill-method-ffill"></a>`pandas.merge_ordered(fill_method='ffill')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="merge-ordered-fill-method-none"></a>`pandas.merge_ordered(fill_method=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual
- [ ] <a id="merge-ordered-how-inner"></a>`pandas.merge_ordered(how='inner')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="merge-ordered-how-left"></a>`pandas.merge_ordered(how='left')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="merge-ordered-how-outer"></a>`pandas.merge_ordered(how='outer')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual
- [ ] <a id="merge-ordered-how-right"></a>`pandas.merge_ordered(how='right')` Enumerate selected rows or keys, including duplicates, missing entries and disjoint inputs. Verify order. annotation, manual

<a id="section-pandas-notna"></a>

## [`pandas.notna`](../../reference/general_functions.md#notna)

- [ ] <a id="notna-obj-false"></a>`pandas.notna(obj=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration
- [ ] <a id="notna-obj-true"></a>`pandas.notna(obj=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. declaration

<a id="section-pandas-pivot-table"></a>

## [`pandas.pivot_table`](../../reference/general_functions.md#pivot-table)

- [ ] <a id="pivot-table-dropna-false"></a>`pandas.pivot_table(dropna=False)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="pivot-table-dropna-true"></a>`pandas.pivot_table(dropna=True)` Count missing keys and values separately. Compare surviving groups, labels and denominators. annotation, boolean default, manual
- [ ] <a id="pivot-table-margins-false"></a>`pandas.pivot_table(margins=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="pivot-table-margins-true"></a>`pandas.pivot_table(margins=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="pivot-table-observed-false"></a>`pandas.pivot_table(observed=False)` Include unused categories and missing keys. Check which combinations occur, in what order and with which reduction identity. annotation, boolean default, manual
- [ ] <a id="pivot-table-observed-true"></a>`pandas.pivot_table(observed=True)` Include unused categories and missing keys. Check which combinations occur, in what order and with which reduction identity. annotation, boolean default, manual
- [ ] <a id="pivot-table-sort-false"></a>`pandas.pivot_table(sort=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="pivot-table-sort-true"></a>`pandas.pivot_table(sort=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual

<a id="section-pandas-qcut"></a>

## [`pandas.qcut`](../../reference/general_functions.md#qcut)

- [ ] <a id="qcut-duplicates-drop"></a>`pandas.qcut(duplicates='drop')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="qcut-duplicates-raise"></a>`pandas.qcut(duplicates='raise')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring, manual
- [ ] <a id="qcut-retbins-false"></a>`pandas.qcut(retbins=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="qcut-retbins-true"></a>`pandas.qcut(retbins=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-timedelta-range"></a>

## [`pandas.timedelta_range`](../../reference/general_functions.md#timedelta-range)

- [ ] <a id="timedelta-range-unit-ms"></a>`pandas.timedelta_range(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="timedelta-range-unit-ns"></a>`pandas.timedelta_range(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="timedelta-range-unit-s"></a>`pandas.timedelta_range(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="timedelta-range-unit-us"></a>`pandas.timedelta_range(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual
- [ ] <a id="timedelta-range-unit-none"></a>`pandas.timedelta_range(unit=None)` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation, manual

<a id="section-pandas-to-datetime"></a>

## [`pandas.to_datetime`](../../reference/general_functions.md#to-datetime)

- [ ] <a id="to-datetime-cache-false"></a>`pandas.to_datetime(cache=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="to-datetime-cache-true"></a>`pandas.to_datetime(cache=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="to-datetime-dayfirst-false"></a>`pandas.to_datetime(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration, manual
- [ ] <a id="to-datetime-dayfirst-true"></a>`pandas.to_datetime(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration, manual
- [ ] <a id="to-datetime-errors-coerce"></a>`pandas.to_datetime(errors='coerce')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration, manual
- [ ] <a id="to-datetime-errors-raise"></a>`pandas.to_datetime(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration, manual
- [ ] <a id="to-datetime-exact-false"></a>`pandas.to_datetime(exact=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="to-datetime-exact-true"></a>`pandas.to_datetime(exact=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, declaration, manual
- [ ] <a id="to-datetime-format-iso8601"></a>`pandas.to_datetime(format='ISO8601')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="to-datetime-format-mixed"></a>`pandas.to_datetime(format='mixed')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. manual list
- [ ] <a id="to-datetime-format-none"></a>`pandas.to_datetime(format=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="to-datetime-utc-false"></a>`pandas.to_datetime(utc=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="to-datetime-utc-true"></a>`pandas.to_datetime(utc=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, declaration, manual
- [ ] <a id="to-datetime-yearfirst-false"></a>`pandas.to_datetime(yearfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration, manual
- [ ] <a id="to-datetime-yearfirst-true"></a>`pandas.to_datetime(yearfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. annotation, boolean default, declaration, manual

<a id="section-pandas-to-numeric"></a>

## [`pandas.to_numeric`](../../reference/general_functions.md#to-numeric)

- [ ] <a id="to-numeric-downcast-float"></a>`pandas.to_numeric(downcast='float')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual list
- [ ] <a id="to-numeric-downcast-integer"></a>`pandas.to_numeric(downcast='integer')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual list
- [ ] <a id="to-numeric-downcast-signed"></a>`pandas.to_numeric(downcast='signed')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual list
- [ ] <a id="to-numeric-downcast-unsigned"></a>`pandas.to_numeric(downcast='unsigned')` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, manual list
- [ ] <a id="to-numeric-downcast-none"></a>`pandas.to_numeric(downcast=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="to-numeric-dtype-backend-numpy-nullable"></a>`pandas.to_numeric(dtype_backend='numpy_nullable')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="to-numeric-dtype-backend-pyarrow"></a>`pandas.to_numeric(dtype_backend='pyarrow')` Check scalar types, missing sentinels, precision at conversion boundaries and storage after round trip. annotation, manual, manual list
- [ ] <a id="to-numeric-errors-coerce"></a>`pandas.to_numeric(errors='coerce')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, manual
- [ ] <a id="to-numeric-errors-raise"></a>`pandas.to_numeric(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, manual

<a id="section-pandas-to-timedelta"></a>

## [`pandas.to_timedelta`](../../reference/general_functions.md#to-timedelta)

- [ ] <a id="to-timedelta-errors-coerce"></a>`pandas.to_timedelta(errors='coerce')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration, manual
- [ ] <a id="to-timedelta-errors-raise"></a>`pandas.to_timedelta(errors='raise')` Mix valid and invalid inputs. Check which entries survive, which become missing and when an error is raised. annotation, declaration, manual
- [ ] <a id="to-timedelta-unit-d"></a>`pandas.to_timedelta(unit='D')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="to-timedelta-unit-w"></a>`pandas.to_timedelta(unit='W')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="to-timedelta-unit-hours"></a>`pandas.to_timedelta(unit='hours')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="to-timedelta-unit-m"></a>`pandas.to_timedelta(unit='m')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="to-timedelta-unit-ms"></a>`pandas.to_timedelta(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="to-timedelta-unit-ns"></a>`pandas.to_timedelta(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="to-timedelta-unit-s"></a>`pandas.to_timedelta(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="to-timedelta-unit-us"></a>`pandas.to_timedelta(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. manual list
- [ ] <a id="to-timedelta-unit-none"></a>`pandas.to_timedelta(unit=None)` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation

<a id="section-pandas-tseries-api-guess-datetime-format"></a>

## [`pandas.tseries.api.guess_datetime_format`](../../reference/general_functions.md#tseries-api-guess-datetime-format)

- [ ] <a id="tseries-api-guess-datetime-format-dayfirst-false"></a>`pandas.tseries.api.guess_datetime_format(dayfirst=False)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. boolean default, declaration, manual
- [ ] <a id="tseries-api-guess-datetime-format-dayfirst-true"></a>`pandas.tseries.api.guess_datetime_format(dayfirst=True)` Include an ambiguous date, an invalid calendar date and mixed timezone offsets. Compare inferred and explicit formats. boolean default, declaration, manual

<a id="section-pandas-util-hash-array"></a>

## [`pandas.util.hash_array`](../../reference/general_functions.md#util-hash-array)

- [ ] <a id="util-hash-array-categorize-false"></a>`pandas.util.hash_array(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="util-hash-array-categorize-true"></a>`pandas.util.hash_array(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-util-hash-pandas-object"></a>

## [`pandas.util.hash_pandas_object`](../../reference/general_functions.md#util-hash-pandas-object)

- [ ] <a id="util-hash-pandas-object-categorize-false"></a>`pandas.util.hash_pandas_object(categorize=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="util-hash-pandas-object-categorize-true"></a>`pandas.util.hash_pandas_object(categorize=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="util-hash-pandas-object-index-false"></a>`pandas.util.hash_pandas_object(index=False)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
- [ ] <a id="util-hash-pandas-object-index-true"></a>`pandas.util.hash_pandas_object(index=True)` Compare identifiers and positions with duplicate labels, blank names, a hierarchical axis and missing fields. annotation, boolean default, manual
