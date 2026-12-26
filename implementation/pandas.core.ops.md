# `pandas.core.ops`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/core/ops/__init__.py](#section-pandas-core-ops-init-py) · [pandas/core/ops/array_ops.py](#section-pandas-core-ops-array-ops-py) · [pandas/core/ops/common.py](#section-pandas-core-ops-common-py) · [pandas/core/ops/dispatch.py](#section-pandas-core-ops-dispatch-py) · [pandas/core/ops/invalid.py](#section-pandas-core-ops-invalid-py) · [pandas/core/ops/mask_ops.py](#section-pandas-core-ops-mask-ops-py) · [pandas/core/ops/missing.py](#section-pandas-core-ops-missing-py)

<a id="section-pandas-core-ops-init-py"></a>

## `pandas/core/ops/__init__.py`

<a id="file-pandas-core-ops-init-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/__init__.py)


<a id="section-pandas-core-ops-array-ops-py"></a>

## `pandas/core/ops/array_ops.py`

<a id="file-pandas-core-ops-array-ops-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/array_ops.py)

- [ ] <a id="array-ops-py-fill-binop-l77"></a>[`fill_binop`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/array_ops.py#L77) (function)
- [ ] <a id="array-ops-py-comp-method-object-array-l118"></a>[`comp_method_OBJECT_ARRAY`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/array_ops.py#L118) (function)
- [ ] <a id="array-ops-py-masked-arith-op-l138"></a>[`_masked_arith_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/array_ops.py#L138) (function)
- [ ] <a id="array-ops-py-na-arithmetic-op-l194"></a>[`_na_arithmetic_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/array_ops.py#L194) (function)
- [ ] <a id="array-ops-py-arithmetic-op-l245"></a>[`arithmetic_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/array_ops.py#L245) (function)
- [ ] <a id="array-ops-py-comparison-op-l297"></a>[`comparison_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/array_ops.py#L297) (function)
- [ ] <a id="array-ops-py-na-logical-op-l367"></a>[`na_logical_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/array_ops.py#L367) (function)
- [ ] <a id="array-ops-py-logical-op-l408"></a>[`logical_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/array_ops.py#L408) (function)
- [ ] <a id="array-ops-py-logical-op-fill-bool-l425"></a>[`logical_op.fill_bool`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/array_ops.py#L425) (nested)
- [ ] <a id="array-ops-py-get-array-op-l479"></a>[`get_array_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/array_ops.py#L479) (function)
- [ ] <a id="array-ops-py-maybe-prepare-scalar-for-op-l522"></a>[`maybe_prepare_scalar_for_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/array_ops.py#L522) (function)
- [ ] <a id="array-ops-py-bool-arith-check-l615"></a>[`_bool_arith_check`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/array_ops.py#L615) (function)

<a id="section-pandas-core-ops-common-py"></a>

## `pandas/core/ops/common.py`

<a id="file-pandas-core-ops-common-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/common.py)

- [ ] <a id="common-py-has-castable-attr-l40"></a>[`has_castable_attr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/common.py#L40) (function)
- [ ] <a id="common-py-raise-if-2d-l45"></a>[`raise_if_2d`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/common.py#L45) (function)
- [ ] <a id="common-py-maybe-warn-listlike-l59"></a>[`maybe_warn_listlike`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/common.py#L59) (function)
- [ ] <a id="common-py-unpack-zerodim-and-defer-l85"></a>[`unpack_zerodim_and_defer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/common.py#L85) (function)
- [ ] <a id="common-py-unpack-zerodim-and-defer-wrapper-l98"></a>[`unpack_zerodim_and_defer.wrapper`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/common.py#L98) (nested)
- [ ] <a id="common-py-unpack-zerodim-and-defer-l104"></a>[`_unpack_zerodim_and_defer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/common.py#L104) (function)
- [ ] <a id="common-py-unpack-zerodim-and-defer-new-method-l123"></a>[`_unpack_zerodim_and_defer.new_method`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/common.py#L123) (nested)
- [ ] <a id="common-py-get-op-result-name-l147"></a>[`get_op_result_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/common.py#L147) (function)
- [ ] <a id="common-py-maybe-match-name-l169"></a>[`_maybe_match_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/common.py#L169) (function)

<a id="section-pandas-core-ops-dispatch-py"></a>

## `pandas/core/ops/dispatch.py`

<a id="file-pandas-core-ops-dispatch-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/dispatch.py)

- [ ] <a id="dispatch-py-should-extension-dispatch-l18"></a>[`should_extension_dispatch`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/dispatch.py#L18) (function)

<a id="section-pandas-core-ops-invalid-py"></a>

## `pandas/core/ops/invalid.py`

<a id="file-pandas-core-ops-invalid-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/invalid.py)

- [ ] <a id="invalid-py-defers-to-l77"></a>[`_defers_to`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/invalid.py#L77) (function)
- [ ] <a id="invalid-py-invalid-comparison-l92"></a>[`invalid_comparison`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/invalid.py#L92) (function)
- [ ] <a id="invalid-py-is-datetimelike-array-l125"></a>[`_is_datetimelike_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/invalid.py#L125) (function)
- [ ] <a id="invalid-py-is-datetimelike-dtype-l134"></a>[`_is_datetimelike_dtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/invalid.py#L134) (function)
- [ ] <a id="invalid-py-operand-repr-l159"></a>[`_operand_repr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/invalid.py#L159) (function)
- [ ] <a id="invalid-py-disallow-datetimelike-logical-op-l166"></a>[`disallow_datetimelike_logical_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/invalid.py#L166) (function)
- [ ] <a id="invalid-py-disallow-datetimelike-logical-ufunc-l193"></a>[`disallow_datetimelike_logical_ufunc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/invalid.py#L193) (function)
- [ ] <a id="invalid-py-make-invalid-op-l249"></a>[`make_invalid_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/invalid.py#L249) (function)
- [ ] <a id="invalid-py-make-invalid-op-invalid-op-l262"></a>[`make_invalid_op.invalid_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/invalid.py#L262) (nested) · [`pandas.MultiIndex.__abs__`](../objects/pandas/MultiIndex.md#multiindex-abs) · [Other names](public.csv)

<a id="section-pandas-core-ops-mask-ops-py"></a>

## `pandas/core/ops/mask_ops.py`

<a id="file-pandas-core-ops-mask-ops-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/mask_ops.py)

- [ ] <a id="mask-ops-py-kleene-or-l20"></a>[`kleene_or`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/mask_ops.py#L20) (function)
- [ ] <a id="mask-ops-py-kleene-xor-l81"></a>[`kleene_xor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/mask_ops.py#L81) (function)
- [ ] <a id="mask-ops-py-kleene-and-l134"></a>[`kleene_and`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/mask_ops.py#L134) (function)
- [ ] <a id="mask-ops-py-raise-for-nan-l192"></a>[`raise_for_nan`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/mask_ops.py#L192) (function)

<a id="section-pandas-core-ops-missing-py"></a>

## `pandas/core/ops/missing.py`

<a id="file-pandas-core-ops-missing-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/missing.py)

- [ ] <a id="missing-py-fill-zeros-l32"></a>[`_fill_zeros`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/missing.py#L32) (function)
- [ ] <a id="missing-py-mask-zero-div-zero-l70"></a>[`mask_zero_div_zero`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/missing.py#L70) (function)
- [ ] <a id="missing-py-dispatch-fill-zeros-l130"></a>[`dispatch_fill_zeros`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/ops/missing.py#L130) (function)
