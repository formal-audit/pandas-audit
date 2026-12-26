# Parameter choices for Other members in api.types

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[api.types.CategoricalDtype](#section-pandas-api-types-categoricaldtype) · [api.types.DatetimeTZDtype](#section-pandas-api-types-datetimetzdtype) · [api.types.IntervalDtype](#section-pandas-api-types-intervaldtype)

<a id="section-pandas-api-types-categoricaldtype"></a>

## [`pandas.api.types.CategoricalDtype`](../../modules/pandas.api.types.md#api-types-categoricaldtype)

- [ ] <a id="api-types-categoricaldtype-ordered-false"></a>`pandas.api.types.CategoricalDtype(ordered=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default
- [ ] <a id="api-types-categoricaldtype-ordered-true"></a>`pandas.api.types.CategoricalDtype(ordered=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation, boolean default

<a id="section-pandas-api-types-datetimetzdtype"></a>

## [`pandas.api.types.DatetimeTZDtype`](../../modules/pandas.api.types.md#api-types-datetimetzdtype)

- [ ] <a id="api-types-datetimetzdtype-unit-ms"></a>`pandas.api.types.DatetimeTZDtype(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="api-types-datetimetzdtype-unit-ns"></a>`pandas.api.types.DatetimeTZDtype(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="api-types-datetimetzdtype-unit-s"></a>`pandas.api.types.DatetimeTZDtype(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation
- [ ] <a id="api-types-datetimetzdtype-unit-us"></a>`pandas.api.types.DatetimeTZDtype(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. annotation

<a id="section-pandas-api-types-intervaldtype"></a>

## [`pandas.api.types.IntervalDtype`](../../modules/pandas.api.types.md#api-types-intervaldtype)

- [ ] <a id="api-types-intervaldtype-closed-both"></a>`pandas.api.types.IntervalDtype(closed='both')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-types-intervaldtype-closed-left"></a>`pandas.api.types.IntervalDtype(closed='left')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-types-intervaldtype-closed-neither"></a>`pandas.api.types.IntervalDtype(closed='neither')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-types-intervaldtype-closed-right"></a>`pandas.api.types.IntervalDtype(closed='right')` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
- [ ] <a id="api-types-intervaldtype-closed-none"></a>`pandas.api.types.IntervalDtype(closed=None)` Place observations on each endpoint, just inside, just outside and in a zero-width interval. annotation
