# Parameter choices for Other members in typing

[All topics](../../README.md) · [Index](README.md) · [Evidence](../choices.csv) · [Audit guide](../../guide.md)

Each item isolates a parameter. Evidence can come from the manual, a type declaration, a default or a registry. Confirm acceptance and required companion arguments before checking the result.

[api.typing.NaTType.as_unit](#section-pandas-api-typing-nattype-as-unit) · [api.typing.NaTType.ceil](#section-pandas-api-typing-nattype-ceil) · [api.typing.NaTType.floor](#section-pandas-api-typing-nattype-floor) · [api.typing.NaTType.round](#section-pandas-api-typing-nattype-round) · [api.typing.NaTType.to_numpy](#section-pandas-api-typing-nattype-to-numpy) · [api.typing.NaTType.to_pydatetime](#section-pandas-api-typing-nattype-to-pydatetime) · [api.typing.NaTType.tz_localize](#section-pandas-api-typing-nattype-tz-localize) · [api.typing.StataReader.read](#section-pandas-api-typing-statareader-read)

<a id="section-pandas-api-typing-nattype-as-unit"></a>

## [`pandas.api.typing.NaTType.as_unit`](../../objects/api.typing/NaTType.md#api-typing-nattype-as-unit)

- [ ] <a id="api-typing-nattype-as-unit-round-ok-false"></a>`pandas.api.typing.NaTType.as_unit(round_ok=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default, declaration
- [ ] <a id="api-typing-nattype-as-unit-round-ok-true"></a>`pandas.api.typing.NaTType.as_unit(round_ok=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. boolean default, declaration
- [ ] <a id="api-typing-nattype-as-unit-unit-ms"></a>`pandas.api.typing.NaTType.as_unit(unit='ms')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. declaration
- [ ] <a id="api-typing-nattype-as-unit-unit-ns"></a>`pandas.api.typing.NaTType.as_unit(unit='ns')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. declaration
- [ ] <a id="api-typing-nattype-as-unit-unit-s"></a>`pandas.api.typing.NaTType.as_unit(unit='s')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. declaration
- [ ] <a id="api-typing-nattype-as-unit-unit-us"></a>`pandas.api.typing.NaTType.as_unit(unit='us')` Round trip integer ticks. Test negative fractions, representable limits and inexact conversion. declaration

<a id="section-pandas-api-typing-nattype-ceil"></a>

## [`pandas.api.typing.NaTType.ceil`](../../objects/api.typing/NaTType.md#api-typing-nattype-ceil)

- [ ] <a id="api-typing-nattype-ceil-ambiguous-nat"></a>`pandas.api.typing.NaTType.ceil(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-ceil-ambiguous-raise"></a>`pandas.api.typing.NaTType.ceil(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-ceil-ambiguous-false"></a>`pandas.api.typing.NaTType.ceil(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-ceil-ambiguous-true"></a>`pandas.api.typing.NaTType.ceil(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-ceil-nonexistent-nat"></a>`pandas.api.typing.NaTType.ceil(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-ceil-nonexistent-raise"></a>`pandas.api.typing.NaTType.ceil(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-ceil-nonexistent-shift-backward"></a>`pandas.api.typing.NaTType.ceil(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-ceil-nonexistent-shift-forward"></a>`pandas.api.typing.NaTType.ceil(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring

<a id="section-pandas-api-typing-nattype-floor"></a>

## [`pandas.api.typing.NaTType.floor`](../../objects/api.typing/NaTType.md#api-typing-nattype-floor)

- [ ] <a id="api-typing-nattype-floor-ambiguous-nat"></a>`pandas.api.typing.NaTType.floor(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-floor-ambiguous-raise"></a>`pandas.api.typing.NaTType.floor(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-floor-ambiguous-false"></a>`pandas.api.typing.NaTType.floor(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-floor-ambiguous-true"></a>`pandas.api.typing.NaTType.floor(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-floor-nonexistent-nat"></a>`pandas.api.typing.NaTType.floor(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-floor-nonexistent-raise"></a>`pandas.api.typing.NaTType.floor(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-floor-nonexistent-shift-backward"></a>`pandas.api.typing.NaTType.floor(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-floor-nonexistent-shift-forward"></a>`pandas.api.typing.NaTType.floor(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring

<a id="section-pandas-api-typing-nattype-round"></a>

## [`pandas.api.typing.NaTType.round`](../../objects/api.typing/NaTType.md#api-typing-nattype-round)

- [ ] <a id="api-typing-nattype-round-ambiguous-nat"></a>`pandas.api.typing.NaTType.round(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-round-ambiguous-raise"></a>`pandas.api.typing.NaTType.round(ambiguous='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-round-ambiguous-false"></a>`pandas.api.typing.NaTType.round(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-round-ambiguous-true"></a>`pandas.api.typing.NaTType.round(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-round-nonexistent-nat"></a>`pandas.api.typing.NaTType.round(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-round-nonexistent-raise"></a>`pandas.api.typing.NaTType.round(nonexistent='raise')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-round-nonexistent-shift-backward"></a>`pandas.api.typing.NaTType.round(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-round-nonexistent-shift-forward"></a>`pandas.api.typing.NaTType.round(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring

<a id="section-pandas-api-typing-nattype-to-numpy"></a>

## [`pandas.api.typing.NaTType.to_numpy`](../../objects/api.typing/NaTType.md#api-typing-nattype-to-numpy)

- [ ] <a id="api-typing-nattype-to-numpy-copy-false"></a>`pandas.api.typing.NaTType.to_numpy(copy=False)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. boolean default, declaration
- [ ] <a id="api-typing-nattype-to-numpy-copy-true"></a>`pandas.api.typing.NaTType.to_numpy(copy=True)` Mutate each result and source separately. Check shared buffers, nested objects, write permissions and warnings. boolean default, declaration

<a id="section-pandas-api-typing-nattype-to-pydatetime"></a>

## [`pandas.api.typing.NaTType.to_pydatetime`](../../objects/api.typing/NaTType.md#api-typing-nattype-to-pydatetime)

- [ ] <a id="api-typing-nattype-to-pydatetime-warn-false"></a>`pandas.api.typing.NaTType.to_pydatetime(warn=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring
- [ ] <a id="api-typing-nattype-to-pydatetime-warn-true"></a>`pandas.api.typing.NaTType.to_pydatetime(warn=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. docstring

<a id="section-pandas-api-typing-nattype-tz-localize"></a>

## [`pandas.api.typing.NaTType.tz_localize`](../../objects/api.typing/NaTType.md#api-typing-nattype-tz-localize)

- [ ] <a id="api-typing-nattype-tz-localize-ambiguous-nat"></a>`pandas.api.typing.NaTType.tz_localize(ambiguous='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-tz-localize-ambiguous-false"></a>`pandas.api.typing.NaTType.tz_localize(ambiguous=False)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-tz-localize-ambiguous-true"></a>`pandas.api.typing.NaTType.tz_localize(ambiguous=True)` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-tz-localize-nonexistent-nat"></a>`pandas.api.typing.NaTType.tz_localize(nonexistent='NaT')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-tz-localize-nonexistent-shift-backward"></a>`pandas.api.typing.NaTType.tz_localize(nonexistent='shift_backward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring
- [ ] <a id="api-typing-nattype-tz-localize-nonexistent-shift-forward"></a>`pandas.api.typing.NaTType.tz_localize(nonexistent='shift_forward')` Include repeated and skipped local times. Verify UTC instants, missing values and exceptions around the transition. docstring

<a id="section-pandas-api-typing-statareader-read"></a>

## [`pandas.api.typing.StataReader.read`](../../objects/api.typing/StataReader.md#api-typing-statareader-read)

- [ ] <a id="api-typing-statareader-read-convert-categoricals-false"></a>`pandas.api.typing.StataReader.read(convert_categoricals=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-statareader-read-convert-categoricals-none"></a>`pandas.api.typing.StataReader.read(convert_categoricals=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-statareader-read-convert-categoricals-true"></a>`pandas.api.typing.StataReader.read(convert_categoricals=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-statareader-read-convert-dates-false"></a>`pandas.api.typing.StataReader.read(convert_dates=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-statareader-read-convert-dates-none"></a>`pandas.api.typing.StataReader.read(convert_dates=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-statareader-read-convert-dates-true"></a>`pandas.api.typing.StataReader.read(convert_dates=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-statareader-read-convert-missing-false"></a>`pandas.api.typing.StataReader.read(convert_missing=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-statareader-read-convert-missing-none"></a>`pandas.api.typing.StataReader.read(convert_missing=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-statareader-read-convert-missing-true"></a>`pandas.api.typing.StataReader.read(convert_missing=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-statareader-read-order-categoricals-false"></a>`pandas.api.typing.StataReader.read(order_categoricals=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-statareader-read-order-categoricals-none"></a>`pandas.api.typing.StataReader.read(order_categoricals=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-statareader-read-order-categoricals-true"></a>`pandas.api.typing.StataReader.read(order_categoricals=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-statareader-read-preserve-dtypes-false"></a>`pandas.api.typing.StataReader.read(preserve_dtypes=False)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-statareader-read-preserve-dtypes-none"></a>`pandas.api.typing.StataReader.read(preserve_dtypes=None)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
- [ ] <a id="api-typing-statareader-read-preserve-dtypes-true"></a>`pandas.api.typing.StataReader.read(preserve_dtypes=True)` Compare this value with omission. Check dispatch, result labels and dtype, warnings and unsupported combinations. annotation
