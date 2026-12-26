# Parameter choices for Window

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[api.typing.Expanding.apply](#section-pandas-api-typing-expanding-apply) · [api.typing.Expanding.corr](#section-pandas-api-typing-expanding-corr) · [api.typing.Expanding.count](#section-pandas-api-typing-expanding-count) · [api.typing.Expanding.cov](#section-pandas-api-typing-expanding-cov) · [api.typing.Expanding.first](#section-pandas-api-typing-expanding-first) · [api.typing.Expanding.kurt](#section-pandas-api-typing-expanding-kurt) · [api.typing.Expanding.last](#section-pandas-api-typing-expanding-last) · [api.typing.Expanding.max](#section-pandas-api-typing-expanding-max) · [api.typing.Expanding.mean](#section-pandas-api-typing-expanding-mean) · [api.typing.Expanding.median](#section-pandas-api-typing-expanding-median) · [api.typing.Expanding.min](#section-pandas-api-typing-expanding-min) · [api.typing.Expanding.nunique](#section-pandas-api-typing-expanding-nunique) · [api.typing.Expanding.quantile](#section-pandas-api-typing-expanding-quantile) · [api.typing.Expanding.rank](#section-pandas-api-typing-expanding-rank) · [api.typing.Expanding.sem](#section-pandas-api-typing-expanding-sem) · [api.typing.Expanding.skew](#section-pandas-api-typing-expanding-skew) · [api.typing.Expanding.std](#section-pandas-api-typing-expanding-std) · [api.typing.Expanding.sum](#section-pandas-api-typing-expanding-sum) · [api.typing.Expanding.var](#section-pandas-api-typing-expanding-var) · [api.typing.ExponentialMovingWindow.corr](#section-pandas-api-typing-exponentialmovingwindow-corr) · [api.typing.ExponentialMovingWindow.cov](#section-pandas-api-typing-exponentialmovingwindow-cov) · [api.typing.ExponentialMovingWindow.mean](#section-pandas-api-typing-exponentialmovingwindow-mean) · [api.typing.ExponentialMovingWindow.std](#section-pandas-api-typing-exponentialmovingwindow-std) · [api.typing.ExponentialMovingWindow.sum](#section-pandas-api-typing-exponentialmovingwindow-sum) · [api.typing.ExponentialMovingWindow.var](#section-pandas-api-typing-exponentialmovingwindow-var) · [api.typing.Rolling.apply](#section-pandas-api-typing-rolling-apply) · [api.typing.Rolling.corr](#section-pandas-api-typing-rolling-corr) · [api.typing.Rolling.count](#section-pandas-api-typing-rolling-count) · [api.typing.Rolling.cov](#section-pandas-api-typing-rolling-cov) · [api.typing.Rolling.first](#section-pandas-api-typing-rolling-first) · [api.typing.Rolling.kurt](#section-pandas-api-typing-rolling-kurt) · [api.typing.Rolling.last](#section-pandas-api-typing-rolling-last) · [api.typing.Rolling.max](#section-pandas-api-typing-rolling-max) · [api.typing.Rolling.mean](#section-pandas-api-typing-rolling-mean) · [api.typing.Rolling.median](#section-pandas-api-typing-rolling-median) · [api.typing.Rolling.min](#section-pandas-api-typing-rolling-min) · [api.typing.Rolling.nunique](#section-pandas-api-typing-rolling-nunique) · [api.typing.Rolling.quantile](#section-pandas-api-typing-rolling-quantile) · [api.typing.Rolling.rank](#section-pandas-api-typing-rolling-rank) · [api.typing.Rolling.sem](#section-pandas-api-typing-rolling-sem) · [api.typing.Rolling.skew](#section-pandas-api-typing-rolling-skew) · [api.typing.Rolling.std](#section-pandas-api-typing-rolling-std) · [api.typing.Rolling.sum](#section-pandas-api-typing-rolling-sum) · [api.typing.Rolling.var](#section-pandas-api-typing-rolling-var) · [api.typing.Window.mean](#section-pandas-api-typing-window-mean) · [api.typing.Window.std](#section-pandas-api-typing-window-std) · [api.typing.Window.sum](#section-pandas-api-typing-window-sum) · [api.typing.Window.var](#section-pandas-api-typing-window-var)

<a id="section-pandas-api-typing-expanding-apply"></a>

## [`pandas.api.typing.Expanding.apply`](../../reference/window.md#api-typing-expanding-apply)

- [ ] <a id="api-typing-expanding-apply-engine-cython"></a>`pandas.api.typing.Expanding.apply(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-apply-engine-numba"></a>`pandas.api.typing.Expanding.apply(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-apply-engine-none"></a>`pandas.api.typing.Expanding.apply(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expanding-apply-raw-false"></a>`pandas.api.typing.Expanding.apply(raw=False)` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-apply-raw-true"></a>`pandas.api.typing.Expanding.apply(raw=True)` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-corr"></a>

## [`pandas.api.typing.Expanding.corr`](../../reference/window.md#api-typing-expanding-corr)

- [ ] <a id="api-typing-expanding-corr-numeric-only-false"></a>`pandas.api.typing.Expanding.corr(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-corr-numeric-only-true"></a>`pandas.api.typing.Expanding.corr(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-corr-pairwise-false"></a>`pandas.api.typing.Expanding.corr(pairwise=False)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation, manual
- [ ] <a id="api-typing-expanding-corr-pairwise-none"></a>`pandas.api.typing.Expanding.corr(pairwise=None)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-expanding-corr-pairwise-true"></a>`pandas.api.typing.Expanding.corr(pairwise=True)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation, manual

<a id="section-pandas-api-typing-expanding-count"></a>

## [`pandas.api.typing.Expanding.count`](../../reference/window.md#api-typing-expanding-count)

- [ ] <a id="api-typing-expanding-count-numeric-only-false"></a>`pandas.api.typing.Expanding.count(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-count-numeric-only-true"></a>`pandas.api.typing.Expanding.count(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-cov"></a>

## [`pandas.api.typing.Expanding.cov`](../../reference/window.md#api-typing-expanding-cov)

- [ ] <a id="api-typing-expanding-cov-numeric-only-false"></a>`pandas.api.typing.Expanding.cov(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-cov-numeric-only-true"></a>`pandas.api.typing.Expanding.cov(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-cov-pairwise-false"></a>`pandas.api.typing.Expanding.cov(pairwise=False)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation, manual
- [ ] <a id="api-typing-expanding-cov-pairwise-none"></a>`pandas.api.typing.Expanding.cov(pairwise=None)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-expanding-cov-pairwise-true"></a>`pandas.api.typing.Expanding.cov(pairwise=True)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation, manual

<a id="section-pandas-api-typing-expanding-first"></a>

## [`pandas.api.typing.Expanding.first`](../../reference/window.md#api-typing-expanding-first)

- [ ] <a id="api-typing-expanding-first-numeric-only-false"></a>`pandas.api.typing.Expanding.first(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-first-numeric-only-true"></a>`pandas.api.typing.Expanding.first(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-kurt"></a>

## [`pandas.api.typing.Expanding.kurt`](../../reference/window.md#api-typing-expanding-kurt)

- [ ] <a id="api-typing-expanding-kurt-numeric-only-false"></a>`pandas.api.typing.Expanding.kurt(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-kurt-numeric-only-true"></a>`pandas.api.typing.Expanding.kurt(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-last"></a>

## [`pandas.api.typing.Expanding.last`](../../reference/window.md#api-typing-expanding-last)

- [ ] <a id="api-typing-expanding-last-numeric-only-false"></a>`pandas.api.typing.Expanding.last(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-last-numeric-only-true"></a>`pandas.api.typing.Expanding.last(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-max"></a>

## [`pandas.api.typing.Expanding.max`](../../reference/window.md#api-typing-expanding-max)

- [ ] <a id="api-typing-expanding-max-engine-cython"></a>`pandas.api.typing.Expanding.max(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-max-engine-numba"></a>`pandas.api.typing.Expanding.max(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-max-engine-none"></a>`pandas.api.typing.Expanding.max(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expanding-max-numeric-only-false"></a>`pandas.api.typing.Expanding.max(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-max-numeric-only-true"></a>`pandas.api.typing.Expanding.max(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-mean"></a>

## [`pandas.api.typing.Expanding.mean`](../../reference/window.md#api-typing-expanding-mean)

- [ ] <a id="api-typing-expanding-mean-engine-cython"></a>`pandas.api.typing.Expanding.mean(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-mean-engine-numba"></a>`pandas.api.typing.Expanding.mean(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-mean-engine-none"></a>`pandas.api.typing.Expanding.mean(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expanding-mean-numeric-only-false"></a>`pandas.api.typing.Expanding.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-mean-numeric-only-true"></a>`pandas.api.typing.Expanding.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-median"></a>

## [`pandas.api.typing.Expanding.median`](../../reference/window.md#api-typing-expanding-median)

- [ ] <a id="api-typing-expanding-median-engine-cython"></a>`pandas.api.typing.Expanding.median(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-median-engine-numba"></a>`pandas.api.typing.Expanding.median(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-median-engine-none"></a>`pandas.api.typing.Expanding.median(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expanding-median-numeric-only-false"></a>`pandas.api.typing.Expanding.median(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-median-numeric-only-true"></a>`pandas.api.typing.Expanding.median(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-min"></a>

## [`pandas.api.typing.Expanding.min`](../../reference/window.md#api-typing-expanding-min)

- [ ] <a id="api-typing-expanding-min-engine-cython"></a>`pandas.api.typing.Expanding.min(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-min-engine-numba"></a>`pandas.api.typing.Expanding.min(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-min-engine-none"></a>`pandas.api.typing.Expanding.min(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expanding-min-numeric-only-false"></a>`pandas.api.typing.Expanding.min(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-min-numeric-only-true"></a>`pandas.api.typing.Expanding.min(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-nunique"></a>

## [`pandas.api.typing.Expanding.nunique`](../../reference/window.md#api-typing-expanding-nunique)

- [ ] <a id="api-typing-expanding-nunique-numeric-only-false"></a>`pandas.api.typing.Expanding.nunique(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-nunique-numeric-only-true"></a>`pandas.api.typing.Expanding.nunique(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-quantile"></a>

## [`pandas.api.typing.Expanding.quantile`](../../reference/window.md#api-typing-expanding-quantile)

- [ ] <a id="api-typing-expanding-quantile-interpolation-higher"></a>`pandas.api.typing.Expanding.quantile(interpolation='higher')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-expanding-quantile-interpolation-linear"></a>`pandas.api.typing.Expanding.quantile(interpolation='linear')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-expanding-quantile-interpolation-lower"></a>`pandas.api.typing.Expanding.quantile(interpolation='lower')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-expanding-quantile-interpolation-midpoint"></a>`pandas.api.typing.Expanding.quantile(interpolation='midpoint')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-expanding-quantile-interpolation-nearest"></a>`pandas.api.typing.Expanding.quantile(interpolation='nearest')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-expanding-quantile-numeric-only-false"></a>`pandas.api.typing.Expanding.quantile(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-quantile-numeric-only-true"></a>`pandas.api.typing.Expanding.quantile(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-rank"></a>

## [`pandas.api.typing.Expanding.rank`](../../reference/window.md#api-typing-expanding-rank)

- [ ] <a id="api-typing-expanding-rank-ascending-false"></a>`pandas.api.typing.Expanding.rank(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-rank-ascending-true"></a>`pandas.api.typing.Expanding.rank(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-rank-method-average"></a>`pandas.api.typing.Expanding.rank(method='average')` Enumerate eligible window members and minimum counts. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-expanding-rank-method-max"></a>`pandas.api.typing.Expanding.rank(method='max')` Enumerate eligible window members and minimum counts. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-expanding-rank-method-min"></a>`pandas.api.typing.Expanding.rank(method='min')` Enumerate eligible window members and minimum counts. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-expanding-rank-numeric-only-false"></a>`pandas.api.typing.Expanding.rank(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-rank-numeric-only-true"></a>`pandas.api.typing.Expanding.rank(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-rank-pct-false"></a>`pandas.api.typing.Expanding.rank(pct=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-rank-pct-true"></a>`pandas.api.typing.Expanding.rank(pct=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-sem"></a>

## [`pandas.api.typing.Expanding.sem`](../../reference/window.md#api-typing-expanding-sem)

- [ ] <a id="api-typing-expanding-sem-numeric-only-false"></a>`pandas.api.typing.Expanding.sem(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-sem-numeric-only-true"></a>`pandas.api.typing.Expanding.sem(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-skew"></a>

## [`pandas.api.typing.Expanding.skew`](../../reference/window.md#api-typing-expanding-skew)

- [ ] <a id="api-typing-expanding-skew-numeric-only-false"></a>`pandas.api.typing.Expanding.skew(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-skew-numeric-only-true"></a>`pandas.api.typing.Expanding.skew(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-std"></a>

## [`pandas.api.typing.Expanding.std`](../../reference/window.md#api-typing-expanding-std)

- [ ] <a id="api-typing-expanding-std-engine-cython"></a>`pandas.api.typing.Expanding.std(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-std-engine-numba"></a>`pandas.api.typing.Expanding.std(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-std-engine-none"></a>`pandas.api.typing.Expanding.std(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expanding-std-numeric-only-false"></a>`pandas.api.typing.Expanding.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-std-numeric-only-true"></a>`pandas.api.typing.Expanding.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-sum"></a>

## [`pandas.api.typing.Expanding.sum`](../../reference/window.md#api-typing-expanding-sum)

- [ ] <a id="api-typing-expanding-sum-engine-cython"></a>`pandas.api.typing.Expanding.sum(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-sum-engine-numba"></a>`pandas.api.typing.Expanding.sum(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-sum-engine-none"></a>`pandas.api.typing.Expanding.sum(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expanding-sum-numeric-only-false"></a>`pandas.api.typing.Expanding.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-sum-numeric-only-true"></a>`pandas.api.typing.Expanding.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-expanding-var"></a>

## [`pandas.api.typing.Expanding.var`](../../reference/window.md#api-typing-expanding-var)

- [ ] <a id="api-typing-expanding-var-engine-cython"></a>`pandas.api.typing.Expanding.var(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-var-engine-numba"></a>`pandas.api.typing.Expanding.var(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-expanding-var-engine-none"></a>`pandas.api.typing.Expanding.var(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-expanding-var-numeric-only-false"></a>`pandas.api.typing.Expanding.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-expanding-var-numeric-only-true"></a>`pandas.api.typing.Expanding.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-exponentialmovingwindow-corr"></a>

## [`pandas.api.typing.ExponentialMovingWindow.corr`](../../reference/window.md#api-typing-exponentialmovingwindow-corr)

- [ ] <a id="api-typing-exponentialmovingwindow-corr-numeric-only-false"></a>`pandas.api.typing.ExponentialMovingWindow.corr(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-exponentialmovingwindow-corr-numeric-only-true"></a>`pandas.api.typing.ExponentialMovingWindow.corr(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-exponentialmovingwindow-corr-pairwise-false"></a>`pandas.api.typing.ExponentialMovingWindow.corr(pairwise=False)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation, manual
- [ ] <a id="api-typing-exponentialmovingwindow-corr-pairwise-none"></a>`pandas.api.typing.ExponentialMovingWindow.corr(pairwise=None)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-exponentialmovingwindow-corr-pairwise-true"></a>`pandas.api.typing.ExponentialMovingWindow.corr(pairwise=True)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation, manual

<a id="section-pandas-api-typing-exponentialmovingwindow-cov"></a>

## [`pandas.api.typing.ExponentialMovingWindow.cov`](../../reference/window.md#api-typing-exponentialmovingwindow-cov)

- [ ] <a id="api-typing-exponentialmovingwindow-cov-bias-false"></a>`pandas.api.typing.ExponentialMovingWindow.cov(bias=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-exponentialmovingwindow-cov-bias-true"></a>`pandas.api.typing.ExponentialMovingWindow.cov(bias=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-exponentialmovingwindow-cov-numeric-only-false"></a>`pandas.api.typing.ExponentialMovingWindow.cov(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-exponentialmovingwindow-cov-numeric-only-true"></a>`pandas.api.typing.ExponentialMovingWindow.cov(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-exponentialmovingwindow-cov-pairwise-false"></a>`pandas.api.typing.ExponentialMovingWindow.cov(pairwise=False)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation, manual
- [ ] <a id="api-typing-exponentialmovingwindow-cov-pairwise-none"></a>`pandas.api.typing.ExponentialMovingWindow.cov(pairwise=None)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-exponentialmovingwindow-cov-pairwise-true"></a>`pandas.api.typing.ExponentialMovingWindow.cov(pairwise=True)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation, manual

<a id="section-pandas-api-typing-exponentialmovingwindow-mean"></a>

## [`pandas.api.typing.ExponentialMovingWindow.mean`](../../reference/window.md#api-typing-exponentialmovingwindow-mean)

- [ ] <a id="api-typing-exponentialmovingwindow-mean-engine-cython"></a>`pandas.api.typing.ExponentialMovingWindow.mean(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list
- [ ] <a id="api-typing-exponentialmovingwindow-mean-engine-numba"></a>`pandas.api.typing.ExponentialMovingWindow.mean(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list
- [ ] <a id="api-typing-exponentialmovingwindow-mean-numeric-only-false"></a>`pandas.api.typing.ExponentialMovingWindow.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-exponentialmovingwindow-mean-numeric-only-true"></a>`pandas.api.typing.ExponentialMovingWindow.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-exponentialmovingwindow-std"></a>

## [`pandas.api.typing.ExponentialMovingWindow.std`](../../reference/window.md#api-typing-exponentialmovingwindow-std)

- [ ] <a id="api-typing-exponentialmovingwindow-std-bias-false"></a>`pandas.api.typing.ExponentialMovingWindow.std(bias=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-exponentialmovingwindow-std-bias-true"></a>`pandas.api.typing.ExponentialMovingWindow.std(bias=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-exponentialmovingwindow-std-numeric-only-false"></a>`pandas.api.typing.ExponentialMovingWindow.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-exponentialmovingwindow-std-numeric-only-true"></a>`pandas.api.typing.ExponentialMovingWindow.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-exponentialmovingwindow-sum"></a>

## [`pandas.api.typing.ExponentialMovingWindow.sum`](../../reference/window.md#api-typing-exponentialmovingwindow-sum)

- [ ] <a id="api-typing-exponentialmovingwindow-sum-engine-cython"></a>`pandas.api.typing.ExponentialMovingWindow.sum(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list
- [ ] <a id="api-typing-exponentialmovingwindow-sum-engine-numba"></a>`pandas.api.typing.ExponentialMovingWindow.sum(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. manual list
- [ ] <a id="api-typing-exponentialmovingwindow-sum-numeric-only-false"></a>`pandas.api.typing.ExponentialMovingWindow.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-exponentialmovingwindow-sum-numeric-only-true"></a>`pandas.api.typing.ExponentialMovingWindow.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-exponentialmovingwindow-var"></a>

## [`pandas.api.typing.ExponentialMovingWindow.var`](../../reference/window.md#api-typing-exponentialmovingwindow-var)

- [ ] <a id="api-typing-exponentialmovingwindow-var-bias-false"></a>`pandas.api.typing.ExponentialMovingWindow.var(bias=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-exponentialmovingwindow-var-bias-true"></a>`pandas.api.typing.ExponentialMovingWindow.var(bias=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-exponentialmovingwindow-var-numeric-only-false"></a>`pandas.api.typing.ExponentialMovingWindow.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-exponentialmovingwindow-var-numeric-only-true"></a>`pandas.api.typing.ExponentialMovingWindow.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-apply"></a>

## [`pandas.api.typing.Rolling.apply`](../../reference/window.md#api-typing-rolling-apply)

- [ ] <a id="api-typing-rolling-apply-engine-cython"></a>`pandas.api.typing.Rolling.apply(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-apply-engine-numba"></a>`pandas.api.typing.Rolling.apply(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-apply-engine-none"></a>`pandas.api.typing.Rolling.apply(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rolling-apply-raw-false"></a>`pandas.api.typing.Rolling.apply(raw=False)` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-apply-raw-true"></a>`pandas.api.typing.Rolling.apply(raw=True)` Record the callback argument class, labels and shape. Check expansion, broadcasting and empty inputs. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-corr"></a>

## [`pandas.api.typing.Rolling.corr`](../../reference/window.md#api-typing-rolling-corr)

- [ ] <a id="api-typing-rolling-corr-numeric-only-false"></a>`pandas.api.typing.Rolling.corr(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-corr-numeric-only-true"></a>`pandas.api.typing.Rolling.corr(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-corr-pairwise-false"></a>`pandas.api.typing.Rolling.corr(pairwise=False)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation, manual
- [ ] <a id="api-typing-rolling-corr-pairwise-none"></a>`pandas.api.typing.Rolling.corr(pairwise=None)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-rolling-corr-pairwise-true"></a>`pandas.api.typing.Rolling.corr(pairwise=True)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation, manual

<a id="section-pandas-api-typing-rolling-count"></a>

## [`pandas.api.typing.Rolling.count`](../../reference/window.md#api-typing-rolling-count)

- [ ] <a id="api-typing-rolling-count-numeric-only-false"></a>`pandas.api.typing.Rolling.count(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-count-numeric-only-true"></a>`pandas.api.typing.Rolling.count(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-cov"></a>

## [`pandas.api.typing.Rolling.cov`](../../reference/window.md#api-typing-rolling-cov)

- [ ] <a id="api-typing-rolling-cov-numeric-only-false"></a>`pandas.api.typing.Rolling.cov(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-cov-numeric-only-true"></a>`pandas.api.typing.Rolling.cov(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-cov-pairwise-false"></a>`pandas.api.typing.Rolling.cov(pairwise=False)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation, manual
- [ ] <a id="api-typing-rolling-cov-pairwise-none"></a>`pandas.api.typing.Rolling.cov(pairwise=None)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation
- [ ] <a id="api-typing-rolling-cov-pairwise-true"></a>`pandas.api.typing.Rolling.cov(pairwise=True)` Compare each pair on its own common valid observations. Check duplicate column labels and the resulting index. annotation, manual

<a id="section-pandas-api-typing-rolling-first"></a>

## [`pandas.api.typing.Rolling.first`](../../reference/window.md#api-typing-rolling-first)

- [ ] <a id="api-typing-rolling-first-numeric-only-false"></a>`pandas.api.typing.Rolling.first(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-first-numeric-only-true"></a>`pandas.api.typing.Rolling.first(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-kurt"></a>

## [`pandas.api.typing.Rolling.kurt`](../../reference/window.md#api-typing-rolling-kurt)

- [ ] <a id="api-typing-rolling-kurt-numeric-only-false"></a>`pandas.api.typing.Rolling.kurt(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-kurt-numeric-only-true"></a>`pandas.api.typing.Rolling.kurt(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-last"></a>

## [`pandas.api.typing.Rolling.last`](../../reference/window.md#api-typing-rolling-last)

- [ ] <a id="api-typing-rolling-last-numeric-only-false"></a>`pandas.api.typing.Rolling.last(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-last-numeric-only-true"></a>`pandas.api.typing.Rolling.last(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-max"></a>

## [`pandas.api.typing.Rolling.max`](../../reference/window.md#api-typing-rolling-max)

- [ ] <a id="api-typing-rolling-max-engine-cython"></a>`pandas.api.typing.Rolling.max(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-max-engine-numba"></a>`pandas.api.typing.Rolling.max(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-max-engine-none"></a>`pandas.api.typing.Rolling.max(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rolling-max-numeric-only-false"></a>`pandas.api.typing.Rolling.max(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-max-numeric-only-true"></a>`pandas.api.typing.Rolling.max(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-mean"></a>

## [`pandas.api.typing.Rolling.mean`](../../reference/window.md#api-typing-rolling-mean)

- [ ] <a id="api-typing-rolling-mean-engine-cython"></a>`pandas.api.typing.Rolling.mean(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-mean-engine-numba"></a>`pandas.api.typing.Rolling.mean(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-mean-engine-none"></a>`pandas.api.typing.Rolling.mean(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rolling-mean-numeric-only-false"></a>`pandas.api.typing.Rolling.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-mean-numeric-only-true"></a>`pandas.api.typing.Rolling.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-median"></a>

## [`pandas.api.typing.Rolling.median`](../../reference/window.md#api-typing-rolling-median)

- [ ] <a id="api-typing-rolling-median-engine-cython"></a>`pandas.api.typing.Rolling.median(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-median-engine-numba"></a>`pandas.api.typing.Rolling.median(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-median-engine-none"></a>`pandas.api.typing.Rolling.median(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rolling-median-numeric-only-false"></a>`pandas.api.typing.Rolling.median(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-median-numeric-only-true"></a>`pandas.api.typing.Rolling.median(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-min"></a>

## [`pandas.api.typing.Rolling.min`](../../reference/window.md#api-typing-rolling-min)

- [ ] <a id="api-typing-rolling-min-engine-cython"></a>`pandas.api.typing.Rolling.min(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-min-engine-numba"></a>`pandas.api.typing.Rolling.min(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-min-engine-none"></a>`pandas.api.typing.Rolling.min(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rolling-min-numeric-only-false"></a>`pandas.api.typing.Rolling.min(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-min-numeric-only-true"></a>`pandas.api.typing.Rolling.min(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-nunique"></a>

## [`pandas.api.typing.Rolling.nunique`](../../reference/window.md#api-typing-rolling-nunique)

- [ ] <a id="api-typing-rolling-nunique-numeric-only-false"></a>`pandas.api.typing.Rolling.nunique(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-nunique-numeric-only-true"></a>`pandas.api.typing.Rolling.nunique(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-quantile"></a>

## [`pandas.api.typing.Rolling.quantile`](../../reference/window.md#api-typing-rolling-quantile)

- [ ] <a id="api-typing-rolling-quantile-interpolation-higher"></a>`pandas.api.typing.Rolling.quantile(interpolation='higher')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-rolling-quantile-interpolation-linear"></a>`pandas.api.typing.Rolling.quantile(interpolation='linear')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-rolling-quantile-interpolation-lower"></a>`pandas.api.typing.Rolling.quantile(interpolation='lower')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-rolling-quantile-interpolation-midpoint"></a>`pandas.api.typing.Rolling.quantile(interpolation='midpoint')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-rolling-quantile-interpolation-nearest"></a>`pandas.api.typing.Rolling.quantile(interpolation='nearest')` Use adjacent ordered values and an exact fractional position. Test ties, extreme magnitudes and dtype limits. annotation, manual
- [ ] <a id="api-typing-rolling-quantile-numeric-only-false"></a>`pandas.api.typing.Rolling.quantile(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-quantile-numeric-only-true"></a>`pandas.api.typing.Rolling.quantile(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-rank"></a>

## [`pandas.api.typing.Rolling.rank`](../../reference/window.md#api-typing-rolling-rank)

- [ ] <a id="api-typing-rolling-rank-ascending-false"></a>`pandas.api.typing.Rolling.rank(ascending=False)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-rank-ascending-true"></a>`pandas.api.typing.Rolling.rank(ascending=True)` Compare order with explicit keys, repeated labels, missing values and tie order. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-rank-method-average"></a>`pandas.api.typing.Rolling.rank(method='average')` Enumerate eligible window members and minimum counts. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-rolling-rank-method-max"></a>`pandas.api.typing.Rolling.rank(method='max')` Enumerate eligible window members and minimum counts. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-rolling-rank-method-min"></a>`pandas.api.typing.Rolling.rank(method='min')` Enumerate eligible window members and minimum counts. Order the valid observations and reconstruct tie ranks. Test missing placement, descending order and percentile scaling. annotation, manual
- [ ] <a id="api-typing-rolling-rank-numeric-only-false"></a>`pandas.api.typing.Rolling.rank(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-rank-numeric-only-true"></a>`pandas.api.typing.Rolling.rank(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-rank-pct-false"></a>`pandas.api.typing.Rolling.rank(pct=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-rank-pct-true"></a>`pandas.api.typing.Rolling.rank(pct=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-sem"></a>

## [`pandas.api.typing.Rolling.sem`](../../reference/window.md#api-typing-rolling-sem)

- [ ] <a id="api-typing-rolling-sem-numeric-only-false"></a>`pandas.api.typing.Rolling.sem(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-sem-numeric-only-true"></a>`pandas.api.typing.Rolling.sem(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-skew"></a>

## [`pandas.api.typing.Rolling.skew`](../../reference/window.md#api-typing-rolling-skew)

- [ ] <a id="api-typing-rolling-skew-numeric-only-false"></a>`pandas.api.typing.Rolling.skew(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-skew-numeric-only-true"></a>`pandas.api.typing.Rolling.skew(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-std"></a>

## [`pandas.api.typing.Rolling.std`](../../reference/window.md#api-typing-rolling-std)

- [ ] <a id="api-typing-rolling-std-engine-cython"></a>`pandas.api.typing.Rolling.std(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-std-engine-numba"></a>`pandas.api.typing.Rolling.std(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-std-engine-none"></a>`pandas.api.typing.Rolling.std(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rolling-std-numeric-only-false"></a>`pandas.api.typing.Rolling.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-std-numeric-only-true"></a>`pandas.api.typing.Rolling.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-sum"></a>

## [`pandas.api.typing.Rolling.sum`](../../reference/window.md#api-typing-rolling-sum)

- [ ] <a id="api-typing-rolling-sum-engine-cython"></a>`pandas.api.typing.Rolling.sum(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-sum-engine-numba"></a>`pandas.api.typing.Rolling.sum(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-sum-engine-none"></a>`pandas.api.typing.Rolling.sum(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rolling-sum-numeric-only-false"></a>`pandas.api.typing.Rolling.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-sum-numeric-only-true"></a>`pandas.api.typing.Rolling.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-rolling-var"></a>

## [`pandas.api.typing.Rolling.var`](../../reference/window.md#api-typing-rolling-var)

- [ ] <a id="api-typing-rolling-var-engine-cython"></a>`pandas.api.typing.Rolling.var(engine='cython')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-var-engine-numba"></a>`pandas.api.typing.Rolling.var(engine='numba')` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation, manual list
- [ ] <a id="api-typing-rolling-var-engine-none"></a>`pandas.api.typing.Rolling.var(engine=None)` Compare values, dtypes, unsupported options, fallback and missing dependency behavior with another implementation. annotation
- [ ] <a id="api-typing-rolling-var-numeric-only-false"></a>`pandas.api.typing.Rolling.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-rolling-var-numeric-only-true"></a>`pandas.api.typing.Rolling.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-window-mean"></a>

## [`pandas.api.typing.Window.mean`](../../reference/window.md#api-typing-window-mean)

- [ ] <a id="api-typing-window-mean-numeric-only-false"></a>`pandas.api.typing.Window.mean(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-window-mean-numeric-only-true"></a>`pandas.api.typing.Window.mean(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-window-std"></a>

## [`pandas.api.typing.Window.std`](../../reference/window.md#api-typing-window-std)

- [ ] <a id="api-typing-window-std-numeric-only-false"></a>`pandas.api.typing.Window.std(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-window-std-numeric-only-true"></a>`pandas.api.typing.Window.std(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-window-sum"></a>

## [`pandas.api.typing.Window.sum`](../../reference/window.md#api-typing-window-sum)

- [ ] <a id="api-typing-window-sum-numeric-only-false"></a>`pandas.api.typing.Window.sum(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-window-sum-numeric-only-true"></a>`pandas.api.typing.Window.sum(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual

<a id="section-pandas-api-typing-window-var"></a>

## [`pandas.api.typing.Window.var`](../../reference/window.md#api-typing-window-var)

- [ ] <a id="api-typing-window-var-numeric-only-false"></a>`pandas.api.typing.Window.var(numeric_only=False)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
- [ ] <a id="api-typing-window-var-numeric-only-true"></a>`pandas.api.typing.Window.var(numeric_only=True)` Include booleans, nullable numbers, temporal values and text. Check selected labels, coercion and errors. annotation, boolean default, manual
