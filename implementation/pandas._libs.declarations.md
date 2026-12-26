# `pandas._libs.declarations`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/_libs/_ujson.pyi](#section-pandas-libs-ujson-pyi) · [pandas/_libs/algos.pxd](#section-pandas-libs-algos-pxd) · [pandas/_libs/algos.pyi](#section-pandas-libs-algos-pyi) · [pandas/_libs/arrays.pxd](#section-pandas-libs-arrays-pxd) · [pandas/_libs/arrays.pyi](#section-pandas-libs-arrays-pyi) · [pandas/_libs/byteswap.pyi](#section-pandas-libs-byteswap-pyi) · [pandas/_libs/dtypes.pxd](#section-pandas-libs-dtypes-pxd) · [pandas/_libs/groupby.pyi](#section-pandas-libs-groupby-pyi) · [pandas/_libs/hashing.pyi](#section-pandas-libs-hashing-pyi) · [pandas/_libs/hashtable.pxd](#section-pandas-libs-hashtable-pxd) · [pandas/_libs/hashtable.pyi](#section-pandas-libs-hashtable-pyi) · [pandas/_libs/index.pyi](#section-pandas-libs-index-pyi) · [pandas/_libs/indexing.pyi](#section-pandas-libs-indexing-pyi) · [pandas/_libs/internals.pyi](#section-pandas-libs-internals-pyi) · [pandas/_libs/interval.pyi](#section-pandas-libs-interval-pyi) · [pandas/_libs/join.pyi](#section-pandas-libs-join-pyi) · [pandas/_libs/khash.pxd](#section-pandas-libs-khash-pxd) · [pandas/_libs/lib.pxd](#section-pandas-libs-lib-pxd) · [pandas/_libs/lib.pyi](#section-pandas-libs-lib-pyi) · [pandas/_libs/missing.pxd](#section-pandas-libs-missing-pxd) · [pandas/_libs/missing.pyi](#section-pandas-libs-missing-pyi) · [pandas/_libs/ops.pyi](#section-pandas-libs-ops-pyi) · [pandas/_libs/ops_dispatch.pyi](#section-pandas-libs-ops-dispatch-pyi) · [pandas/_libs/parsers.pyi](#section-pandas-libs-parsers-pyi) · [pandas/_libs/portable.pxd](#section-pandas-libs-portable-pxd) · [pandas/_libs/properties.pyi](#section-pandas-libs-properties-pyi) · [pandas/_libs/reshape.pyi](#section-pandas-libs-reshape-pyi) · [pandas/_libs/sas.pyi](#section-pandas-libs-sas-pyi) · [pandas/_libs/sparse.pyi](#section-pandas-libs-sparse-pyi) · [pandas/_libs/testing.pyi](#section-pandas-libs-testing-pyi) · [pandas/_libs/tslib.pyi](#section-pandas-libs-tslib-pyi) · [pandas/_libs/util.pxd](#section-pandas-libs-util-pxd) · [pandas/_libs/writers.pyi](#section-pandas-libs-writers-pyi)

<a id="section-pandas-libs-ujson-pyi"></a>

## `pandas/_libs/_ujson.pyi`

<a id="file-pandas-libs-ujson-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/_ujson.pyi)

- [ ] <a id="ujson-pyi-ujson-dumps-l6"></a>[`ujson_dumps`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/_ujson.pyi#L6) (stub)
- [ ] <a id="ujson-pyi-ujson-loads-l18"></a>[`ujson_loads`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/_ujson.pyi#L18) (stub)

<a id="section-pandas-libs-algos-pxd"></a>

## `pandas/_libs/algos.pxd`

<a id="file-pandas-libs-algos-pxd"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pxd)

- [ ] <a id="algos-pxd-kth-smallest-c-l19"></a>[`kth_smallest_c`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pxd#L19) (declaration)
- [ ] <a id="algos-pxd-moments-add-value-l22"></a>[`moments_add_value`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pxd#L22) (cython)
- [ ] <a id="algos-pxd-moments-reduce-l63"></a>[`moments_reduce`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pxd#L63) (declaration)
- [ ] <a id="algos-pxd-calc-skew-l71"></a>[`calc_skew`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pxd#L71) (cython)
- [ ] <a id="algos-pxd-calc-kurt-l88"></a>[`calc_kurt`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pxd#L88) (cython)
- [ ] <a id="algos-pxd-get-rank-nan-fill-val-l119"></a>[`get_rank_nan_fill_val`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pxd#L119) (declaration)

<a id="section-pandas-libs-algos-pyi"></a>

## `pandas/_libs/algos.pyi`

<a id="file-pandas-libs-algos-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi)

- [ ] <a id="algos-pyi-infinity-l11"></a>[`Infinity`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L11) (stub)
- [ ] <a id="algos-pyi-infinity-eq-l12"></a>[`Infinity.__eq__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L12) (stub)
- [ ] <a id="algos-pyi-infinity-ne-l13"></a>[`Infinity.__ne__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L13) (stub)
- [ ] <a id="algos-pyi-infinity-lt-l14"></a>[`Infinity.__lt__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L14) (stub)
- [ ] <a id="algos-pyi-infinity-le-l15"></a>[`Infinity.__le__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L15) (stub)
- [ ] <a id="algos-pyi-infinity-gt-l16"></a>[`Infinity.__gt__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L16) (stub)
- [ ] <a id="algos-pyi-infinity-ge-l17"></a>[`Infinity.__ge__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L17) (stub)
- [ ] <a id="algos-pyi-neginfinity-l19"></a>[`NegInfinity`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L19) (stub)
- [ ] <a id="algos-pyi-neginfinity-eq-l20"></a>[`NegInfinity.__eq__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L20) (stub)
- [ ] <a id="algos-pyi-neginfinity-ne-l21"></a>[`NegInfinity.__ne__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L21) (stub)
- [ ] <a id="algos-pyi-neginfinity-lt-l22"></a>[`NegInfinity.__lt__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L22) (stub)
- [ ] <a id="algos-pyi-neginfinity-le-l23"></a>[`NegInfinity.__le__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L23) (stub)
- [ ] <a id="algos-pyi-neginfinity-gt-l24"></a>[`NegInfinity.__gt__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L24) (stub)
- [ ] <a id="algos-pyi-neginfinity-ge-l25"></a>[`NegInfinity.__ge__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L25) (stub)
- [ ] <a id="algos-pyi-unique-deltas-l27"></a>[`unique_deltas`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L27) (stub)
- [ ] <a id="algos-pyi-is-lexsorted-l30"></a>[`is_lexsorted`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L30) (stub)
- [ ] <a id="algos-pyi-groupsort-indexer-l31"></a>[`groupsort_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L31) (stub)
- [ ] <a id="algos-pyi-kth-smallest-l38"></a>[`kth_smallest`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L38) (stub)
- [ ] <a id="algos-pyi-nancorr-l46"></a>[`nancorr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L46) (stub)
- [ ] <a id="algos-pyi-nancorr-spearman-l51"></a>[`nancorr_spearman`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L51) (stub)
- [ ] <a id="algos-pyi-nancorr-kendall-l55"></a>[`nancorr_kendall`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L55) (stub)
- [ ] <a id="algos-pyi-validate-limit-l62"></a>[`validate_limit`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L62) (stub)
- [ ] <a id="algos-pyi-get-fill-indexer-l63"></a>[`get_fill_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L63) (stub)
- [ ] <a id="algos-pyi-pad-l67"></a>[`pad`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L67) (stub)
- [ ] <a id="algos-pyi-pad-inplace-l72"></a>[`pad_inplace`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L72) (stub)
- [ ] <a id="algos-pyi-pad-2d-inplace-l77"></a>[`pad_2d_inplace`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L77) (stub)
- [ ] <a id="algos-pyi-backfill-l82"></a>[`backfill`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L82) (stub)
- [ ] <a id="algos-pyi-backfill-inplace-l87"></a>[`backfill_inplace`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L87) (stub)
- [ ] <a id="algos-pyi-backfill-2d-inplace-l92"></a>[`backfill_2d_inplace`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L92) (stub)
- [ ] <a id="algos-pyi-scalar-fillna-inplace-l97"></a>[`scalar_fillna_inplace`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L97) (stub)
- [ ] <a id="algos-pyi-scalar-fillna-2d-inplace-l104"></a>[`scalar_fillna_2d_inplace`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L104) (stub)
- [ ] <a id="algos-pyi-is-monotonic-l109"></a>[`is_monotonic`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L109) (stub)
- [ ] <a id="algos-pyi-rank-1d-l118"></a>[`rank_1d`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L118) (stub)
- [ ] <a id="algos-pyi-rank-2d-l128"></a>[`rank_2d`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L128) (stub)
- [ ] <a id="algos-pyi-diff-2d-l137"></a>[`diff_2d`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L137) (stub)
- [ ] <a id="algos-pyi-scalar-skew-l149"></a>[`scalar_skew`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L149) (stub)
- [ ] <a id="algos-pyi-scalar-kurt-l154"></a>[`scalar_kurt`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L154) (stub)
- [ ] <a id="algos-pyi-axis-skew-l159"></a>[`axis_skew`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L159) (stub)
- [ ] <a id="algos-pyi-axis-kurt-l165"></a>[`axis_kurt`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L165) (stub)
- [ ] <a id="algos-pyi-ensure-platform-int-l171"></a>[`ensure_platform_int`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L171) (stub)
- [ ] <a id="algos-pyi-ensure-object-l172"></a>[`ensure_object`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L172) (stub)
- [ ] <a id="algos-pyi-ensure-float64-l173"></a>[`ensure_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L173) (stub)
- [ ] <a id="algos-pyi-ensure-int8-l174"></a>[`ensure_int8`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L174) (stub)
- [ ] <a id="algos-pyi-ensure-int16-l175"></a>[`ensure_int16`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L175) (stub)
- [ ] <a id="algos-pyi-ensure-int32-l176"></a>[`ensure_int32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L176) (stub)
- [ ] <a id="algos-pyi-ensure-int64-l177"></a>[`ensure_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L177) (stub)
- [ ] <a id="algos-pyi-ensure-uint64-l178"></a>[`ensure_uint64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L178) (stub)
- [ ] <a id="algos-pyi-take-1d-int8-int8-l179"></a>[`take_1d_int8_int8`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L179) (stub)
- [ ] <a id="algos-pyi-take-1d-int8-int32-l186"></a>[`take_1d_int8_int32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L186) (stub)
- [ ] <a id="algos-pyi-take-1d-int8-int64-l193"></a>[`take_1d_int8_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L193) (stub)
- [ ] <a id="algos-pyi-take-1d-int8-float64-l200"></a>[`take_1d_int8_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L200) (stub)
- [ ] <a id="algos-pyi-take-1d-int16-int16-l207"></a>[`take_1d_int16_int16`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L207) (stub)
- [ ] <a id="algos-pyi-take-1d-int16-int32-l214"></a>[`take_1d_int16_int32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L214) (stub)
- [ ] <a id="algos-pyi-take-1d-int16-int64-l221"></a>[`take_1d_int16_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L221) (stub)
- [ ] <a id="algos-pyi-take-1d-int16-float64-l228"></a>[`take_1d_int16_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L228) (stub)
- [ ] <a id="algos-pyi-take-1d-int32-int32-l235"></a>[`take_1d_int32_int32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L235) (stub)
- [ ] <a id="algos-pyi-take-1d-int32-int64-l242"></a>[`take_1d_int32_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L242) (stub)
- [ ] <a id="algos-pyi-take-1d-int32-float64-l249"></a>[`take_1d_int32_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L249) (stub)
- [ ] <a id="algos-pyi-take-1d-int64-int64-l256"></a>[`take_1d_int64_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L256) (stub)
- [ ] <a id="algos-pyi-take-1d-uint16-uint16-l263"></a>[`take_1d_uint16_uint16`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L263) (stub)
- [ ] <a id="algos-pyi-take-1d-uint32-uint32-l270"></a>[`take_1d_uint32_uint32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L270) (stub)
- [ ] <a id="algos-pyi-take-1d-uint64-uint64-l277"></a>[`take_1d_uint64_uint64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L277) (stub)
- [ ] <a id="algos-pyi-take-1d-int64-float64-l284"></a>[`take_1d_int64_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L284) (stub)
- [ ] <a id="algos-pyi-take-1d-float32-float32-l291"></a>[`take_1d_float32_float32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L291) (stub)
- [ ] <a id="algos-pyi-take-1d-float32-float64-l298"></a>[`take_1d_float32_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L298) (stub)
- [ ] <a id="algos-pyi-take-1d-float64-float64-l305"></a>[`take_1d_float64_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L305) (stub)
- [ ] <a id="algos-pyi-take-1d-object-object-l312"></a>[`take_1d_object_object`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L312) (stub)
- [ ] <a id="algos-pyi-take-1d-bool-bool-l319"></a>[`take_1d_bool_bool`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L319) (stub)
- [ ] <a id="algos-pyi-take-1d-bool-object-l326"></a>[`take_1d_bool_object`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L326) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-int8-int8-l333"></a>[`take_2d_axis0_int8_int8`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L333) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-int8-int32-l340"></a>[`take_2d_axis0_int8_int32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L340) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-int8-int64-l347"></a>[`take_2d_axis0_int8_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L347) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-int8-float64-l354"></a>[`take_2d_axis0_int8_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L354) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-int16-int16-l361"></a>[`take_2d_axis0_int16_int16`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L361) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-int16-int32-l368"></a>[`take_2d_axis0_int16_int32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L368) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-int16-int64-l375"></a>[`take_2d_axis0_int16_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L375) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-int16-float64-l382"></a>[`take_2d_axis0_int16_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L382) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-int32-int32-l389"></a>[`take_2d_axis0_int32_int32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L389) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-int32-int64-l396"></a>[`take_2d_axis0_int32_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L396) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-int32-float64-l403"></a>[`take_2d_axis0_int32_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L403) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-int64-int64-l410"></a>[`take_2d_axis0_int64_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L410) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-int64-float64-l417"></a>[`take_2d_axis0_int64_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L417) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-uint16-uint16-l424"></a>[`take_2d_axis0_uint16_uint16`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L424) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-uint32-uint32-l431"></a>[`take_2d_axis0_uint32_uint32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L431) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-uint64-uint64-l438"></a>[`take_2d_axis0_uint64_uint64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L438) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-float32-float32-l445"></a>[`take_2d_axis0_float32_float32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L445) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-float32-float64-l452"></a>[`take_2d_axis0_float32_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L452) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-float64-float64-l459"></a>[`take_2d_axis0_float64_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L459) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-object-object-l466"></a>[`take_2d_axis0_object_object`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L466) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-bool-bool-l473"></a>[`take_2d_axis0_bool_bool`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L473) (stub)
- [ ] <a id="algos-pyi-take-2d-axis0-bool-object-l480"></a>[`take_2d_axis0_bool_object`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L480) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-int8-int8-l487"></a>[`take_2d_axis1_int8_int8`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L487) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-int8-int32-l494"></a>[`take_2d_axis1_int8_int32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L494) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-int8-int64-l501"></a>[`take_2d_axis1_int8_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L501) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-int8-float64-l508"></a>[`take_2d_axis1_int8_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L508) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-int16-int16-l515"></a>[`take_2d_axis1_int16_int16`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L515) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-int16-int32-l522"></a>[`take_2d_axis1_int16_int32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L522) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-int16-int64-l529"></a>[`take_2d_axis1_int16_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L529) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-int16-float64-l536"></a>[`take_2d_axis1_int16_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L536) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-int32-int32-l543"></a>[`take_2d_axis1_int32_int32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L543) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-int32-int64-l550"></a>[`take_2d_axis1_int32_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L550) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-int32-float64-l557"></a>[`take_2d_axis1_int32_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L557) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-int64-int64-l564"></a>[`take_2d_axis1_int64_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L564) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-uint16-uint16-l571"></a>[`take_2d_axis1_uint16_uint16`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L571) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-uint32-uint32-l578"></a>[`take_2d_axis1_uint32_uint32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L578) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-uint64-uint64-l585"></a>[`take_2d_axis1_uint64_uint64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L585) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-int64-float64-l592"></a>[`take_2d_axis1_int64_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L592) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-float32-float32-l599"></a>[`take_2d_axis1_float32_float32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L599) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-float32-float64-l606"></a>[`take_2d_axis1_float32_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L606) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-float64-float64-l613"></a>[`take_2d_axis1_float64_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L613) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-object-object-l620"></a>[`take_2d_axis1_object_object`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L620) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-bool-bool-l627"></a>[`take_2d_axis1_bool_bool`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L627) (stub)
- [ ] <a id="algos-pyi-take-2d-axis1-bool-object-l634"></a>[`take_2d_axis1_bool_object`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L634) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-int8-int8-l641"></a>[`take_2d_multi_int8_int8`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L641) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-int8-int32-l648"></a>[`take_2d_multi_int8_int32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L648) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-int8-int64-l655"></a>[`take_2d_multi_int8_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L655) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-int8-float64-l662"></a>[`take_2d_multi_int8_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L662) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-int16-int16-l669"></a>[`take_2d_multi_int16_int16`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L669) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-int16-int32-l676"></a>[`take_2d_multi_int16_int32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L676) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-int16-int64-l683"></a>[`take_2d_multi_int16_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L683) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-int16-float64-l690"></a>[`take_2d_multi_int16_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L690) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-int32-int32-l697"></a>[`take_2d_multi_int32_int32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L697) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-int32-int64-l704"></a>[`take_2d_multi_int32_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L704) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-int32-float64-l711"></a>[`take_2d_multi_int32_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L711) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-int64-float64-l718"></a>[`take_2d_multi_int64_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L718) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-float32-float32-l725"></a>[`take_2d_multi_float32_float32`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L725) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-float32-float64-l732"></a>[`take_2d_multi_float32_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L732) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-float64-float64-l739"></a>[`take_2d_multi_float64_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L739) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-object-object-l746"></a>[`take_2d_multi_object_object`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L746) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-bool-bool-l753"></a>[`take_2d_multi_bool_bool`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L753) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-bool-object-l760"></a>[`take_2d_multi_bool_object`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L760) (stub)
- [ ] <a id="algos-pyi-take-2d-multi-int64-int64-l767"></a>[`take_2d_multi_int64_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/algos.pyi#L767) (stub)

<a id="section-pandas-libs-arrays-pxd"></a>

## `pandas/_libs/arrays.pxd`

<a id="file-pandas-libs-arrays-pxd"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pxd)

- [ ] <a id="arrays-pxd-ndarraybacked-l5"></a>[`NDArrayBacked`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pxd#L5) (class)
- [ ] <a id="arrays-pxd-ndarraybacked-from-backing-data-l10"></a>[`NDArrayBacked._from_backing_data`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pxd#L10) (declaration)
- [ ] <a id="arrays-pxd-ndarraybacked-setstate-l11"></a>[`NDArrayBacked.__setstate__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pxd#L11) (declaration)

<a id="section-pandas-libs-arrays-pyi"></a>

## `pandas/_libs/arrays.pyi`

<a id="file-pandas-libs-arrays-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi)

- [ ] <a id="arrays-pyi-ndarraybacked-l12"></a>[`NDArrayBacked`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L12) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-init-l15"></a>[`NDArrayBacked.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L15) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-simple-new-l17"></a>[`NDArrayBacked._simple_new`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L17) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-from-backing-data-l18"></a>[`NDArrayBacked._from_backing_data`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L18) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-setstate-l19"></a>[`NDArrayBacked.__setstate__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L19) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-len-l20"></a>[`NDArrayBacked.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L20) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-shape-l22"></a>[`NDArrayBacked.shape`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L22) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-ndim-l24"></a>[`NDArrayBacked.ndim`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L24) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-size-l26"></a>[`NDArrayBacked.size`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L26) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-nbytes-l28"></a>[`NDArrayBacked.nbytes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L28) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-copy-l29"></a>[`NDArrayBacked.copy`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L29) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-delete-l30"></a>[`NDArrayBacked.delete`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L30) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-swapaxes-l31"></a>[`NDArrayBacked.swapaxes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L31) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-repeat-l32"></a>[`NDArrayBacked.repeat`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L32) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-reshape-l33"></a>[`NDArrayBacked.reshape`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L33) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-ravel-l34"></a>[`NDArrayBacked.ravel`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L34) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-t-l36"></a>[`NDArrayBacked.T`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L36) (stub)
- [ ] <a id="arrays-pyi-ndarraybacked-concat-same-type-l38"></a>[`NDArrayBacked._concat_same_type`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/arrays.pyi#L38) (stub)

<a id="section-pandas-libs-byteswap-pyi"></a>

## `pandas/_libs/byteswap.pyi`

<a id="file-pandas-libs-byteswap-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/byteswap.pyi)

- [ ] <a id="byteswap-pyi-read-float-with-byteswap-l1"></a>[`read_float_with_byteswap`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/byteswap.pyi#L1) (stub)
- [ ] <a id="byteswap-pyi-read-double-with-byteswap-l2"></a>[`read_double_with_byteswap`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/byteswap.pyi#L2) (stub)
- [ ] <a id="byteswap-pyi-read-uint16-with-byteswap-l3"></a>[`read_uint16_with_byteswap`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/byteswap.pyi#L3) (stub)
- [ ] <a id="byteswap-pyi-read-uint32-with-byteswap-l4"></a>[`read_uint32_with_byteswap`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/byteswap.pyi#L4) (stub)
- [ ] <a id="byteswap-pyi-read-uint64-with-byteswap-l5"></a>[`read_uint64_with_byteswap`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/byteswap.pyi#L5) (stub)

<a id="section-pandas-libs-dtypes-pxd"></a>

## `pandas/_libs/dtypes.pxd`

<a id="file-pandas-libs-dtypes-pxd"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/dtypes.pxd)


<a id="section-pandas-libs-groupby-pyi"></a>

## `pandas/_libs/groupby.pyi`

<a id="file-pandas-libs-groupby-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi)

- [ ] <a id="groupby-pyi-group-median-float64-l7"></a>[`group_median_float64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L7) (stub)
- [ ] <a id="groupby-pyi-group-cumprod-l18"></a>[`group_cumprod`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L18) (stub)
- [ ] <a id="groupby-pyi-group-cumsum-l28"></a>[`group_cumsum`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L28) (stub)
- [ ] <a id="groupby-pyi-group-shift-indexer-l38"></a>[`group_shift_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L38) (stub)
- [ ] <a id="groupby-pyi-group-fillna-indexer-l44"></a>[`group_fillna_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L44) (stub)
- [ ] <a id="groupby-pyi-group-any-all-l52"></a>[`group_any_all`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L52) (stub)
- [ ] <a id="groupby-pyi-group-sum-l61"></a>[`group_sum`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L61) (stub)
- [ ] <a id="groupby-pyi-group-prod-l73"></a>[`group_prod`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L73) (stub)
- [ ] <a id="groupby-pyi-group-var-l83"></a>[`group_var`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L83) (stub)
- [ ] <a id="groupby-pyi-group-skew-l96"></a>[`group_skew`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L96) (stub)
- [ ] <a id="groupby-pyi-group-kurt-l105"></a>[`group_kurt`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L105) (stub)
- [ ] <a id="groupby-pyi-group-mean-l114"></a>[`group_mean`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L114) (stub)
- [ ] <a id="groupby-pyi-group-ohlc-l125"></a>[`group_ohlc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L125) (stub)
- [ ] <a id="groupby-pyi-group-quantile-l134"></a>[`group_quantile`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L134) (stub)
- [ ] <a id="groupby-pyi-group-last-l146"></a>[`group_last`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L146) (stub)
- [ ] <a id="groupby-pyi-group-nth-l157"></a>[`group_nth`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L157) (stub)
- [ ] <a id="groupby-pyi-group-first-last-indexer-l169"></a>[`group_first_last_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L169) (stub)
- [ ] <a id="groupby-pyi-group-rank-l176"></a>[`group_rank`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L176) (stub)
- [ ] <a id="groupby-pyi-group-max-l188"></a>[`group_max`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L188) (stub)
- [ ] <a id="groupby-pyi-group-min-l199"></a>[`group_min`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L199) (stub)
- [ ] <a id="groupby-pyi-group-idxmin-idxmax-l210"></a>[`group_idxmin_idxmax`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L210) (stub)
- [ ] <a id="groupby-pyi-group-cummin-l222"></a>[`group_cummin`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L222) (stub)
- [ ] <a id="groupby-pyi-group-cummax-l232"></a>[`group_cummax`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/groupby.pyi#L232) (stub)

<a id="section-pandas-libs-hashing-pyi"></a>

## `pandas/_libs/hashing.pyi`

<a id="file-pandas-libs-hashing-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashing.pyi)

- [ ] <a id="hashing-pyi-hash-object-array-l5"></a>[`hash_object_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashing.pyi#L5) (stub)

<a id="section-pandas-libs-hashtable-pxd"></a>

## `pandas/_libs/hashtable.pxd`

<a id="file-pandas-libs-hashtable-pxd"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd)

- [ ] <a id="hashtable-pxd-hashtable-l40"></a>[`HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L40) (class)
- [ ] <a id="hashtable-pxd-uint64hashtable-l43"></a>[`UInt64HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L43) (class)
- [ ] <a id="hashtable-pxd-uint64hashtable-get-item-l48"></a>[`UInt64HashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L48) (declaration)
- [ ] <a id="hashtable-pxd-uint64hashtable-set-item-l49"></a>[`UInt64HashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L49) (declaration)
- [ ] <a id="hashtable-pxd-uint64hashtable-get-na-l50"></a>[`UInt64HashTable.get_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L50) (declaration)
- [ ] <a id="hashtable-pxd-uint64hashtable-set-na-l51"></a>[`UInt64HashTable.set_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L51) (declaration)
- [ ] <a id="hashtable-pxd-int64hashtable-l53"></a>[`Int64HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L53) (class)
- [ ] <a id="hashtable-pxd-int64hashtable-get-item-l58"></a>[`Int64HashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L58) (declaration)
- [ ] <a id="hashtable-pxd-int64hashtable-set-item-l59"></a>[`Int64HashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L59) (declaration)
- [ ] <a id="hashtable-pxd-int64hashtable-get-na-l60"></a>[`Int64HashTable.get_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L60) (declaration)
- [ ] <a id="hashtable-pxd-int64hashtable-set-na-l61"></a>[`Int64HashTable.set_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L61) (declaration)
- [ ] <a id="hashtable-pxd-uint32hashtable-l63"></a>[`UInt32HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L63) (class)
- [ ] <a id="hashtable-pxd-uint32hashtable-get-item-l68"></a>[`UInt32HashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L68) (declaration)
- [ ] <a id="hashtable-pxd-uint32hashtable-set-item-l69"></a>[`UInt32HashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L69) (declaration)
- [ ] <a id="hashtable-pxd-uint32hashtable-get-na-l70"></a>[`UInt32HashTable.get_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L70) (declaration)
- [ ] <a id="hashtable-pxd-uint32hashtable-set-na-l71"></a>[`UInt32HashTable.set_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L71) (declaration)
- [ ] <a id="hashtable-pxd-int32hashtable-l73"></a>[`Int32HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L73) (class)
- [ ] <a id="hashtable-pxd-int32hashtable-get-item-l78"></a>[`Int32HashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L78) (declaration)
- [ ] <a id="hashtable-pxd-int32hashtable-set-item-l79"></a>[`Int32HashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L79) (declaration)
- [ ] <a id="hashtable-pxd-int32hashtable-get-na-l80"></a>[`Int32HashTable.get_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L80) (declaration)
- [ ] <a id="hashtable-pxd-int32hashtable-set-na-l81"></a>[`Int32HashTable.set_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L81) (declaration)
- [ ] <a id="hashtable-pxd-uint16hashtable-l83"></a>[`UInt16HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L83) (class)
- [ ] <a id="hashtable-pxd-uint16hashtable-get-item-l88"></a>[`UInt16HashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L88) (declaration)
- [ ] <a id="hashtable-pxd-uint16hashtable-set-item-l89"></a>[`UInt16HashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L89) (declaration)
- [ ] <a id="hashtable-pxd-uint16hashtable-get-na-l90"></a>[`UInt16HashTable.get_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L90) (declaration)
- [ ] <a id="hashtable-pxd-uint16hashtable-set-na-l91"></a>[`UInt16HashTable.set_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L91) (declaration)
- [ ] <a id="hashtable-pxd-int16hashtable-l93"></a>[`Int16HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L93) (class)
- [ ] <a id="hashtable-pxd-int16hashtable-get-item-l98"></a>[`Int16HashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L98) (declaration)
- [ ] <a id="hashtable-pxd-int16hashtable-set-item-l99"></a>[`Int16HashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L99) (declaration)
- [ ] <a id="hashtable-pxd-int16hashtable-get-na-l100"></a>[`Int16HashTable.get_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L100) (declaration)
- [ ] <a id="hashtable-pxd-int16hashtable-set-na-l101"></a>[`Int16HashTable.set_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L101) (declaration)
- [ ] <a id="hashtable-pxd-uint8hashtable-l103"></a>[`UInt8HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L103) (class)
- [ ] <a id="hashtable-pxd-uint8hashtable-get-item-l108"></a>[`UInt8HashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L108) (declaration)
- [ ] <a id="hashtable-pxd-uint8hashtable-set-item-l109"></a>[`UInt8HashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L109) (declaration)
- [ ] <a id="hashtable-pxd-uint8hashtable-get-na-l110"></a>[`UInt8HashTable.get_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L110) (declaration)
- [ ] <a id="hashtable-pxd-uint8hashtable-set-na-l111"></a>[`UInt8HashTable.set_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L111) (declaration)
- [ ] <a id="hashtable-pxd-int8hashtable-l113"></a>[`Int8HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L113) (class)
- [ ] <a id="hashtable-pxd-int8hashtable-get-item-l118"></a>[`Int8HashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L118) (declaration)
- [ ] <a id="hashtable-pxd-int8hashtable-set-item-l119"></a>[`Int8HashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L119) (declaration)
- [ ] <a id="hashtable-pxd-int8hashtable-get-na-l120"></a>[`Int8HashTable.get_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L120) (declaration)
- [ ] <a id="hashtable-pxd-int8hashtable-set-na-l121"></a>[`Int8HashTable.set_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L121) (declaration)
- [ ] <a id="hashtable-pxd-float64hashtable-l123"></a>[`Float64HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L123) (class)
- [ ] <a id="hashtable-pxd-float64hashtable-get-item-l128"></a>[`Float64HashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L128) (declaration)
- [ ] <a id="hashtable-pxd-float64hashtable-set-item-l129"></a>[`Float64HashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L129) (declaration)
- [ ] <a id="hashtable-pxd-float64hashtable-get-na-l130"></a>[`Float64HashTable.get_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L130) (declaration)
- [ ] <a id="hashtable-pxd-float64hashtable-set-na-l131"></a>[`Float64HashTable.set_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L131) (declaration)
- [ ] <a id="hashtable-pxd-float32hashtable-l133"></a>[`Float32HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L133) (class)
- [ ] <a id="hashtable-pxd-float32hashtable-get-item-l138"></a>[`Float32HashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L138) (declaration)
- [ ] <a id="hashtable-pxd-float32hashtable-set-item-l139"></a>[`Float32HashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L139) (declaration)
- [ ] <a id="hashtable-pxd-float32hashtable-get-na-l140"></a>[`Float32HashTable.get_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L140) (declaration)
- [ ] <a id="hashtable-pxd-float32hashtable-set-na-l141"></a>[`Float32HashTable.set_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L141) (declaration)
- [ ] <a id="hashtable-pxd-complex64hashtable-l143"></a>[`Complex64HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L143) (class)
- [ ] <a id="hashtable-pxd-complex64hashtable-get-item-l148"></a>[`Complex64HashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L148) (declaration)
- [ ] <a id="hashtable-pxd-complex64hashtable-set-item-l149"></a>[`Complex64HashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L149) (declaration)
- [ ] <a id="hashtable-pxd-complex64hashtable-get-na-l150"></a>[`Complex64HashTable.get_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L150) (declaration)
- [ ] <a id="hashtable-pxd-complex64hashtable-set-na-l151"></a>[`Complex64HashTable.set_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L151) (declaration)
- [ ] <a id="hashtable-pxd-complex128hashtable-l153"></a>[`Complex128HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L153) (class)
- [ ] <a id="hashtable-pxd-complex128hashtable-get-item-l158"></a>[`Complex128HashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L158) (declaration)
- [ ] <a id="hashtable-pxd-complex128hashtable-set-item-l159"></a>[`Complex128HashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L159) (declaration)
- [ ] <a id="hashtable-pxd-complex128hashtable-get-na-l160"></a>[`Complex128HashTable.get_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L160) (declaration)
- [ ] <a id="hashtable-pxd-complex128hashtable-set-na-l161"></a>[`Complex128HashTable.set_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L161) (declaration)
- [ ] <a id="hashtable-pxd-pyobjecthashtable-l163"></a>[`PyObjectHashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L163) (class)
- [ ] <a id="hashtable-pxd-pyobjecthashtable-get-item-l166"></a>[`PyObjectHashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L166) (declaration)
- [ ] <a id="hashtable-pxd-pyobjecthashtable-set-item-l167"></a>[`PyObjectHashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L167) (declaration)
- [ ] <a id="hashtable-pxd-stringhashtable-l170"></a>[`StringHashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L170) (class)
- [ ] <a id="hashtable-pxd-stringhashtable-get-item-l173"></a>[`StringHashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L173) (declaration)
- [ ] <a id="hashtable-pxd-stringhashtable-set-item-l174"></a>[`StringHashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L174) (declaration)
- [ ] <a id="hashtable-pxd-vector-l180"></a>[`Vector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L180) (class)
- [ ] <a id="hashtable-pxd-int64vector-l183"></a>[`Int64Vector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L183) (class)
- [ ] <a id="hashtable-pxd-int64vector-resize-l187"></a>[`Int64Vector.resize`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L187) (declaration)
- [ ] <a id="hashtable-pxd-int64vector-to-array-l188"></a>[`Int64Vector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L188) (declaration)
- [ ] <a id="hashtable-pxd-int64vector-append-l189"></a>[`Int64Vector.append`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L189) (declaration)
- [ ] <a id="hashtable-pxd-int64vector-extend-l190"></a>[`Int64Vector.extend`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pxd#L190) (declaration)

<a id="section-pandas-libs-hashtable-pyi"></a>

## `pandas/_libs/hashtable.pyi`

<a id="file-pandas-libs-hashtable-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi)

- [ ] <a id="hashtable-pyi-unique-label-indices-l13"></a>[`unique_label_indices`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L13) (stub)
- [ ] <a id="hashtable-pyi-factorizer-l17"></a>[`Factorizer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L17) (stub)
- [ ] <a id="hashtable-pyi-factorizer-new-l20"></a>[`Factorizer.__new__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L20) (stub)
- [ ] <a id="hashtable-pyi-factorizer-get-count-l21"></a>[`Factorizer.get_count`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L21) (stub)
- [ ] <a id="hashtable-pyi-factorizer-factorize-l22"></a>[`Factorizer.factorize`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L22) (stub)
- [ ] <a id="hashtable-pyi-factorizer-hash-inner-join-l29"></a>[`Factorizer.hash_inner_join`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L29) (stub)
- [ ] <a id="hashtable-pyi-objectfactorizer-l33"></a>[`ObjectFactorizer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L33) (stub)
- [ ] <a id="hashtable-pyi-int64factorizer-l37"></a>[`Int64Factorizer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L37) (stub)
- [ ] <a id="hashtable-pyi-uint64factorizer-l41"></a>[`UInt64Factorizer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L41) (stub)
- [ ] <a id="hashtable-pyi-int32factorizer-l45"></a>[`Int32Factorizer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L45) (stub)
- [ ] <a id="hashtable-pyi-uint32factorizer-l49"></a>[`UInt32Factorizer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L49) (stub)
- [ ] <a id="hashtable-pyi-int16factorizer-l53"></a>[`Int16Factorizer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L53) (stub)
- [ ] <a id="hashtable-pyi-uint16factorizer-l57"></a>[`UInt16Factorizer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L57) (stub)
- [ ] <a id="hashtable-pyi-int8factorizer-l61"></a>[`Int8Factorizer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L61) (stub)
- [ ] <a id="hashtable-pyi-uint8factorizer-l65"></a>[`UInt8Factorizer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L65) (stub)
- [ ] <a id="hashtable-pyi-float64factorizer-l69"></a>[`Float64Factorizer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L69) (stub)
- [ ] <a id="hashtable-pyi-float32factorizer-l73"></a>[`Float32Factorizer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L73) (stub)
- [ ] <a id="hashtable-pyi-complex64factorizer-l77"></a>[`Complex64Factorizer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L77) (stub)
- [ ] <a id="hashtable-pyi-complex128factorizer-l81"></a>[`Complex128Factorizer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L81) (stub)
- [ ] <a id="hashtable-pyi-int64vector-l85"></a>[`Int64Vector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L85) (stub)
- [ ] <a id="hashtable-pyi-int64vector-init-l86"></a>[`Int64Vector.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L86) (stub)
- [ ] <a id="hashtable-pyi-int64vector-len-l87"></a>[`Int64Vector.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L87) (stub)
- [ ] <a id="hashtable-pyi-int64vector-to-array-l88"></a>[`Int64Vector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L88) (stub)
- [ ] <a id="hashtable-pyi-int32vector-l90"></a>[`Int32Vector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L90) (stub)
- [ ] <a id="hashtable-pyi-int32vector-init-l91"></a>[`Int32Vector.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L91) (stub)
- [ ] <a id="hashtable-pyi-int32vector-len-l92"></a>[`Int32Vector.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L92) (stub)
- [ ] <a id="hashtable-pyi-int32vector-to-array-l93"></a>[`Int32Vector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L93) (stub)
- [ ] <a id="hashtable-pyi-int16vector-l95"></a>[`Int16Vector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L95) (stub)
- [ ] <a id="hashtable-pyi-int16vector-init-l96"></a>[`Int16Vector.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L96) (stub)
- [ ] <a id="hashtable-pyi-int16vector-len-l97"></a>[`Int16Vector.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L97) (stub)
- [ ] <a id="hashtable-pyi-int16vector-to-array-l98"></a>[`Int16Vector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L98) (stub)
- [ ] <a id="hashtable-pyi-int8vector-l100"></a>[`Int8Vector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L100) (stub)
- [ ] <a id="hashtable-pyi-int8vector-init-l101"></a>[`Int8Vector.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L101) (stub)
- [ ] <a id="hashtable-pyi-int8vector-len-l102"></a>[`Int8Vector.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L102) (stub)
- [ ] <a id="hashtable-pyi-int8vector-to-array-l103"></a>[`Int8Vector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L103) (stub)
- [ ] <a id="hashtable-pyi-uint64vector-l105"></a>[`UInt64Vector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L105) (stub)
- [ ] <a id="hashtable-pyi-uint64vector-init-l106"></a>[`UInt64Vector.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L106) (stub)
- [ ] <a id="hashtable-pyi-uint64vector-len-l107"></a>[`UInt64Vector.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L107) (stub)
- [ ] <a id="hashtable-pyi-uint64vector-to-array-l108"></a>[`UInt64Vector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L108) (stub)
- [ ] <a id="hashtable-pyi-uint32vector-l110"></a>[`UInt32Vector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L110) (stub)
- [ ] <a id="hashtable-pyi-uint32vector-init-l111"></a>[`UInt32Vector.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L111) (stub)
- [ ] <a id="hashtable-pyi-uint32vector-len-l112"></a>[`UInt32Vector.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L112) (stub)
- [ ] <a id="hashtable-pyi-uint32vector-to-array-l113"></a>[`UInt32Vector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L113) (stub)
- [ ] <a id="hashtable-pyi-uint16vector-l115"></a>[`UInt16Vector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L115) (stub)
- [ ] <a id="hashtable-pyi-uint16vector-init-l116"></a>[`UInt16Vector.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L116) (stub)
- [ ] <a id="hashtable-pyi-uint16vector-len-l117"></a>[`UInt16Vector.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L117) (stub)
- [ ] <a id="hashtable-pyi-uint16vector-to-array-l118"></a>[`UInt16Vector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L118) (stub)
- [ ] <a id="hashtable-pyi-uint8vector-l120"></a>[`UInt8Vector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L120) (stub)
- [ ] <a id="hashtable-pyi-uint8vector-init-l121"></a>[`UInt8Vector.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L121) (stub)
- [ ] <a id="hashtable-pyi-uint8vector-len-l122"></a>[`UInt8Vector.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L122) (stub)
- [ ] <a id="hashtable-pyi-uint8vector-to-array-l123"></a>[`UInt8Vector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L123) (stub)
- [ ] <a id="hashtable-pyi-float64vector-l125"></a>[`Float64Vector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L125) (stub)
- [ ] <a id="hashtable-pyi-float64vector-init-l126"></a>[`Float64Vector.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L126) (stub)
- [ ] <a id="hashtable-pyi-float64vector-len-l127"></a>[`Float64Vector.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L127) (stub)
- [ ] <a id="hashtable-pyi-float64vector-to-array-l128"></a>[`Float64Vector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L128) (stub)
- [ ] <a id="hashtable-pyi-float32vector-l130"></a>[`Float32Vector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L130) (stub)
- [ ] <a id="hashtable-pyi-float32vector-init-l131"></a>[`Float32Vector.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L131) (stub)
- [ ] <a id="hashtable-pyi-float32vector-len-l132"></a>[`Float32Vector.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L132) (stub)
- [ ] <a id="hashtable-pyi-float32vector-to-array-l133"></a>[`Float32Vector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L133) (stub)
- [ ] <a id="hashtable-pyi-complex128vector-l135"></a>[`Complex128Vector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L135) (stub)
- [ ] <a id="hashtable-pyi-complex128vector-init-l136"></a>[`Complex128Vector.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L136) (stub)
- [ ] <a id="hashtable-pyi-complex128vector-len-l137"></a>[`Complex128Vector.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L137) (stub)
- [ ] <a id="hashtable-pyi-complex128vector-to-array-l138"></a>[`Complex128Vector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L138) (stub)
- [ ] <a id="hashtable-pyi-complex64vector-l140"></a>[`Complex64Vector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L140) (stub)
- [ ] <a id="hashtable-pyi-complex64vector-init-l141"></a>[`Complex64Vector.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L141) (stub)
- [ ] <a id="hashtable-pyi-complex64vector-len-l142"></a>[`Complex64Vector.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L142) (stub)
- [ ] <a id="hashtable-pyi-complex64vector-to-array-l143"></a>[`Complex64Vector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L143) (stub)
- [ ] <a id="hashtable-pyi-stringvector-l145"></a>[`StringVector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L145) (stub)
- [ ] <a id="hashtable-pyi-stringvector-init-l146"></a>[`StringVector.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L146) (stub)
- [ ] <a id="hashtable-pyi-stringvector-len-l147"></a>[`StringVector.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L147) (stub)
- [ ] <a id="hashtable-pyi-stringvector-to-array-l148"></a>[`StringVector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L148) (stub)
- [ ] <a id="hashtable-pyi-objectvector-l150"></a>[`ObjectVector`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L150) (stub)
- [ ] <a id="hashtable-pyi-objectvector-init-l151"></a>[`ObjectVector.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L151) (stub)
- [ ] <a id="hashtable-pyi-objectvector-len-l152"></a>[`ObjectVector.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L152) (stub)
- [ ] <a id="hashtable-pyi-objectvector-to-array-l153"></a>[`ObjectVector.to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L153) (stub)
- [ ] <a id="hashtable-pyi-hashtable-l155"></a>[`HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L155) (stub)
- [ ] <a id="hashtable-pyi-hashtable-new-l159"></a>[`HashTable.__new__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L159) (stub)
- [ ] <a id="hashtable-pyi-hashtable-len-l160"></a>[`HashTable.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L160) (stub)
- [ ] <a id="hashtable-pyi-hashtable-contains-l161"></a>[`HashTable.__contains__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L161) (stub)
- [ ] <a id="hashtable-pyi-hashtable-sizeof-l162"></a>[`HashTable.sizeof`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L162) (stub)
- [ ] <a id="hashtable-pyi-hashtable-get-state-l163"></a>[`HashTable.get_state`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L163) (stub)
- [ ] <a id="hashtable-pyi-hashtable-get-item-l165"></a>[`HashTable.get_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L165) (stub)
- [ ] <a id="hashtable-pyi-hashtable-set-item-l166"></a>[`HashTable.set_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L166) (stub)
- [ ] <a id="hashtable-pyi-hashtable-get-na-l167"></a>[`HashTable.get_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L167) (stub)
- [ ] <a id="hashtable-pyi-hashtable-set-na-l168"></a>[`HashTable.set_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L168) (stub)
- [ ] <a id="hashtable-pyi-hashtable-map-locations-l169"></a>[`HashTable.map_locations`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L169) (stub)
- [ ] <a id="hashtable-pyi-hashtable-lookup-l174"></a>[`HashTable.lookup`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L174) (stub)
- [ ] <a id="hashtable-pyi-hashtable-get-labels-l179"></a>[`HashTable.get_labels`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L179) (stub)
- [ ] <a id="hashtable-pyi-hashtable-unique-l189"></a>[`HashTable.unique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L189) (stub)
- [ ] <a id="hashtable-pyi-hashtable-unique-l197"></a>[`HashTable.unique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L197) (stub)
- [ ] <a id="hashtable-pyi-hashtable-unique-l205"></a>[`HashTable.unique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L205) (stub)
- [ ] <a id="hashtable-pyi-hashtable-factorize-l215"></a>[`HashTable.factorize`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L215) (stub)
- [ ] <a id="hashtable-pyi-hashtable-hash-inner-join-l223"></a>[`HashTable.hash_inner_join`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L223) (stub)
- [ ] <a id="hashtable-pyi-complex128hashtable-l227"></a>[`Complex128HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L227) (stub)
- [ ] <a id="hashtable-pyi-complex64hashtable-l228"></a>[`Complex64HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L228) (stub)
- [ ] <a id="hashtable-pyi-float64hashtable-l229"></a>[`Float64HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L229) (stub)
- [ ] <a id="hashtable-pyi-float32hashtable-l230"></a>[`Float32HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L230) (stub)
- [ ] <a id="hashtable-pyi-int64hashtable-l232"></a>[`Int64HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L232) (stub)
- [ ] <a id="hashtable-pyi-int64hashtable-get-labels-groupby-l234"></a>[`Int64HashTable.get_labels_groupby`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L234) (stub)
- [ ] <a id="hashtable-pyi-int64hashtable-map-keys-to-values-l238"></a>[`Int64HashTable.map_keys_to_values`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L238) (stub)
- [ ] <a id="hashtable-pyi-int32hashtable-l244"></a>[`Int32HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L244) (stub)
- [ ] <a id="hashtable-pyi-int16hashtable-l245"></a>[`Int16HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L245) (stub)
- [ ] <a id="hashtable-pyi-int8hashtable-l246"></a>[`Int8HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L246) (stub)
- [ ] <a id="hashtable-pyi-uint64hashtable-l247"></a>[`UInt64HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L247) (stub)
- [ ] <a id="hashtable-pyi-uint32hashtable-l248"></a>[`UInt32HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L248) (stub)
- [ ] <a id="hashtable-pyi-uint16hashtable-l249"></a>[`UInt16HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L249) (stub)
- [ ] <a id="hashtable-pyi-uint8hashtable-l250"></a>[`UInt8HashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L250) (stub)
- [ ] <a id="hashtable-pyi-stringhashtable-l251"></a>[`StringHashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L251) (stub)
- [ ] <a id="hashtable-pyi-pyobjecthashtable-l252"></a>[`PyObjectHashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L252) (stub)
- [ ] <a id="hashtable-pyi-intphashtable-l253"></a>[`IntpHashTable`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L253) (stub)
- [ ] <a id="hashtable-pyi-duplicated-l255"></a>[`duplicated`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L255) (stub)
- [ ] <a id="hashtable-pyi-mode-l260"></a>[`mode`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L260) (stub)
- [ ] <a id="hashtable-pyi-value-count-l263"></a>[`value_count`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L263) (stub)
- [ ] <a id="hashtable-pyi-ismember-l270"></a>[`ismember`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L270) (stub)
- [ ] <a id="hashtable-pyi-get-indexer-non-unique-l276"></a>[`get_indexer_non_unique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L276) (stub)
- [ ] <a id="hashtable-pyi-get-hashtable-trace-domain-l281"></a>[`get_hashtable_trace_domain`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L281) (stub)
- [ ] <a id="hashtable-pyi-object-hash-l282"></a>[`object_hash`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L282) (stub)
- [ ] <a id="hashtable-pyi-objects-are-equal-l283"></a>[`objects_are_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/hashtable.pyi#L283) (stub)

<a id="section-pandas-libs-index-pyi"></a>

## `pandas/_libs/index.pyi`

<a id="file-pandas-libs-index-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi)

- [ ] <a id="index-pyi-indexengine-l13"></a>[`IndexEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L13) (stub)
- [ ] <a id="index-pyi-indexengine-init-l15"></a>[`IndexEngine.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L15) (stub)
- [ ] <a id="index-pyi-indexengine-contains-l16"></a>[`IndexEngine.__contains__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L16) (stub)
- [ ] <a id="index-pyi-indexengine-get-loc-l19"></a>[`IndexEngine.get_loc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L19) (stub)
- [ ] <a id="index-pyi-indexengine-sizeof-l20"></a>[`IndexEngine.sizeof`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L20) (stub)
- [ ] <a id="index-pyi-indexengine-sizeof-l21"></a>[`IndexEngine.__sizeof__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L21) (stub)
- [ ] <a id="index-pyi-indexengine-is-unique-l23"></a>[`IndexEngine.is_unique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L23) (stub)
- [ ] <a id="index-pyi-indexengine-is-monotonic-increasing-l25"></a>[`IndexEngine.is_monotonic_increasing`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L25) (stub)
- [ ] <a id="index-pyi-indexengine-is-monotonic-decreasing-l27"></a>[`IndexEngine.is_monotonic_decreasing`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L27) (stub)
- [ ] <a id="index-pyi-indexengine-is-mapping-populated-l29"></a>[`IndexEngine.is_mapping_populated`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L29) (stub)
- [ ] <a id="index-pyi-indexengine-clear-mapping-l30"></a>[`IndexEngine.clear_mapping`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L30) (stub)
- [ ] <a id="index-pyi-indexengine-get-indexer-l31"></a>[`IndexEngine.get_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L31) (stub)
- [ ] <a id="index-pyi-indexengine-get-indexer-non-unique-l32"></a>[`IndexEngine.get_indexer_non_unique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L32) (stub)
- [ ] <a id="index-pyi-maskedindexengine-l37"></a>[`MaskedIndexEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L37) (stub)
- [ ] <a id="index-pyi-maskedindexengine-init-l38"></a>[`MaskedIndexEngine.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L38) (stub)
- [ ] <a id="index-pyi-maskedindexengine-get-indexer-non-unique-l39"></a>[`MaskedIndexEngine.get_indexer_non_unique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L39) (stub)
- [ ] <a id="index-pyi-float64engine-l43"></a>[`Float64Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L43) (stub)
- [ ] <a id="index-pyi-float32engine-l44"></a>[`Float32Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L44) (stub)
- [ ] <a id="index-pyi-complex128engine-l45"></a>[`Complex128Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L45) (stub)
- [ ] <a id="index-pyi-complex64engine-l46"></a>[`Complex64Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L46) (stub)
- [ ] <a id="index-pyi-int64engine-l47"></a>[`Int64Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L47) (stub)
- [ ] <a id="index-pyi-int32engine-l48"></a>[`Int32Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L48) (stub)
- [ ] <a id="index-pyi-int16engine-l49"></a>[`Int16Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L49) (stub)
- [ ] <a id="index-pyi-int8engine-l50"></a>[`Int8Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L50) (stub)
- [ ] <a id="index-pyi-uint64engine-l51"></a>[`UInt64Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L51) (stub)
- [ ] <a id="index-pyi-uint32engine-l52"></a>[`UInt32Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L52) (stub)
- [ ] <a id="index-pyi-uint16engine-l53"></a>[`UInt16Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L53) (stub)
- [ ] <a id="index-pyi-uint8engine-l54"></a>[`UInt8Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L54) (stub)
- [ ] <a id="index-pyi-objectengine-l55"></a>[`ObjectEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L55) (stub)
- [ ] <a id="index-pyi-stringengine-l56"></a>[`StringEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L56) (stub)
- [ ] <a id="index-pyi-datetimeengine-l57"></a>[`DatetimeEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L57) (stub)
- [ ] <a id="index-pyi-timedeltaengine-l58"></a>[`TimedeltaEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L58) (stub)
- [ ] <a id="index-pyi-periodengine-l59"></a>[`PeriodEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L59) (stub)
- [ ] <a id="index-pyi-boolengine-l60"></a>[`BoolEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L60) (stub)
- [ ] <a id="index-pyi-maskedfloat64engine-l61"></a>[`MaskedFloat64Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L61) (stub)
- [ ] <a id="index-pyi-maskedfloat32engine-l62"></a>[`MaskedFloat32Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L62) (stub)
- [ ] <a id="index-pyi-maskedcomplex128engine-l63"></a>[`MaskedComplex128Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L63) (stub)
- [ ] <a id="index-pyi-maskedcomplex64engine-l64"></a>[`MaskedComplex64Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L64) (stub)
- [ ] <a id="index-pyi-maskedint64engine-l65"></a>[`MaskedInt64Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L65) (stub)
- [ ] <a id="index-pyi-maskedint32engine-l66"></a>[`MaskedInt32Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L66) (stub)
- [ ] <a id="index-pyi-maskedint16engine-l67"></a>[`MaskedInt16Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L67) (stub)
- [ ] <a id="index-pyi-maskedint8engine-l68"></a>[`MaskedInt8Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L68) (stub)
- [ ] <a id="index-pyi-maskeduint64engine-l69"></a>[`MaskedUInt64Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L69) (stub)
- [ ] <a id="index-pyi-maskeduint32engine-l70"></a>[`MaskedUInt32Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L70) (stub)
- [ ] <a id="index-pyi-maskeduint16engine-l71"></a>[`MaskedUInt16Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L71) (stub)
- [ ] <a id="index-pyi-maskeduint8engine-l72"></a>[`MaskedUInt8Engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L72) (stub)
- [ ] <a id="index-pyi-maskedboolengine-l73"></a>[`MaskedBoolEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L73) (stub)
- [ ] <a id="index-pyi-stringobjectengine-l75"></a>[`StringObjectEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L75) (stub)
- [ ] <a id="index-pyi-stringobjectengine-init-l76"></a>[`StringObjectEngine.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L76) (stub)
- [ ] <a id="index-pyi-basemultiindexcodesengine-l78"></a>[`BaseMultiIndexCodesEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L78) (stub)
- [ ] <a id="index-pyi-basemultiindexcodesengine-init-l82"></a>[`BaseMultiIndexCodesEngine.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L82) (stub)
- [ ] <a id="index-pyi-basemultiindexcodesengine-get-indexer-l88"></a>[`BaseMultiIndexCodesEngine.get_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L88) (stub)
- [ ] <a id="index-pyi-basemultiindexcodesengine-extract-level-codes-l89"></a>[`BaseMultiIndexCodesEngine._extract_level_codes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L89) (stub)
- [ ] <a id="index-pyi-extensionengine-l91"></a>[`ExtensionEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L91) (stub)
- [ ] <a id="index-pyi-extensionengine-init-l92"></a>[`ExtensionEngine.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L92) (stub)
- [ ] <a id="index-pyi-extensionengine-contains-l93"></a>[`ExtensionEngine.__contains__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L93) (stub)
- [ ] <a id="index-pyi-extensionengine-get-loc-l94"></a>[`ExtensionEngine.get_loc`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L94) (stub)
- [ ] <a id="index-pyi-extensionengine-get-indexer-l95"></a>[`ExtensionEngine.get_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L95) (stub)
- [ ] <a id="index-pyi-extensionengine-get-indexer-non-unique-l96"></a>[`ExtensionEngine.get_indexer_non_unique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L96) (stub)
- [ ] <a id="index-pyi-extensionengine-is-unique-l101"></a>[`ExtensionEngine.is_unique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L101) (stub)
- [ ] <a id="index-pyi-extensionengine-is-monotonic-increasing-l103"></a>[`ExtensionEngine.is_monotonic_increasing`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L103) (stub)
- [ ] <a id="index-pyi-extensionengine-is-monotonic-decreasing-l105"></a>[`ExtensionEngine.is_monotonic_decreasing`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L105) (stub)
- [ ] <a id="index-pyi-extensionengine-sizeof-l106"></a>[`ExtensionEngine.sizeof`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L106) (stub)
- [ ] <a id="index-pyi-extensionengine-clear-mapping-l107"></a>[`ExtensionEngine.clear_mapping`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/index.pyi#L107) (stub)

<a id="section-pandas-libs-indexing-pyi"></a>

## `pandas/_libs/indexing.pyi`

<a id="file-pandas-libs-indexing-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/indexing.pyi)

- [ ] <a id="indexing-pyi-ndframeindexerbase-l10"></a>[`NDFrameIndexerBase`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/indexing.pyi#L10) (stub)
- [ ] <a id="indexing-pyi-ndframeindexerbase-init-l15"></a>[`NDFrameIndexerBase.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/indexing.pyi#L15) (stub)
- [ ] <a id="indexing-pyi-ndframeindexerbase-ndim-l17"></a>[`NDFrameIndexerBase.ndim`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/indexing.pyi#L17) (stub)

<a id="section-pandas-libs-internals-pyi"></a>

## `pandas/_libs/internals.pyi`

<a id="file-pandas-libs-internals-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi)

- [ ] <a id="internals-pyi-slice-len-l23"></a>[`slice_len`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L23) (stub)
- [ ] <a id="internals-pyi-get-concat-blkno-indexers-l24"></a>[`get_concat_blkno_indexers`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L24) (stub)
- [ ] <a id="internals-pyi-get-blkno-indexers-l27"></a>[`get_blkno_indexers`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L27) (stub)
- [ ] <a id="internals-pyi-get-blkno-placements-l31"></a>[`get_blkno_placements`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L31) (stub)
- [ ] <a id="internals-pyi-update-blklocs-and-blknos-l35"></a>[`update_blklocs_and_blknos`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L35) (stub)
- [ ] <a id="internals-pyi-blockplacement-l43"></a>[`BlockPlacement`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L43) (stub)
- [ ] <a id="internals-pyi-blockplacement-new-l44"></a>[`BlockPlacement.__new__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L44) (stub)
- [ ] <a id="internals-pyi-blockplacement-indexer-l46"></a>[`BlockPlacement.indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L46) (stub)
- [ ] <a id="internals-pyi-blockplacement-as-array-l48"></a>[`BlockPlacement.as_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L48) (stub)
- [ ] <a id="internals-pyi-blockplacement-as-slice-l50"></a>[`BlockPlacement.as_slice`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L50) (stub)
- [ ] <a id="internals-pyi-blockplacement-is-slice-like-l52"></a>[`BlockPlacement.is_slice_like`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L52) (stub)
- [ ] <a id="internals-pyi-blockplacement-getitem-l54"></a>[`BlockPlacement.__getitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L54) (stub)
- [ ] <a id="internals-pyi-blockplacement-getitem-l58"></a>[`BlockPlacement.__getitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L58) (stub)
- [ ] <a id="internals-pyi-blockplacement-iter-l59"></a>[`BlockPlacement.__iter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L59) (stub)
- [ ] <a id="internals-pyi-blockplacement-len-l60"></a>[`BlockPlacement.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L60) (stub)
- [ ] <a id="internals-pyi-blockplacement-delete-l61"></a>[`BlockPlacement.delete`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L61) (stub)
- [ ] <a id="internals-pyi-blockplacement-increment-above-l62"></a>[`BlockPlacement.increment_above`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L62) (stub)
- [ ] <a id="internals-pyi-blockplacement-add-l63"></a>[`BlockPlacement.add`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L63) (stub)
- [ ] <a id="internals-pyi-blockplacement-append-l64"></a>[`BlockPlacement.append`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L64) (stub)
- [ ] <a id="internals-pyi-blockplacement-tile-for-unstack-l65"></a>[`BlockPlacement.tile_for_unstack`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L65) (stub)
- [ ] <a id="internals-pyi-block-l67"></a>[`Block`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L67) (stub)
- [ ] <a id="internals-pyi-block-new-l72"></a>[`Block.__new__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L72) (stub)
- [ ] <a id="internals-pyi-block-slice-block-rows-l79"></a>[`Block.slice_block_rows`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L79) (stub)
- [ ] <a id="internals-pyi-blockmanager-l81"></a>[`BlockManager`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L81) (stub)
- [ ] <a id="internals-pyi-blockmanager-init-l89"></a>[`BlockManager.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L89) (stub)
- [ ] <a id="internals-pyi-blockmanager-get-slice-l92"></a>[`BlockManager.get_slice`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L92) (stub)
- [ ] <a id="internals-pyi-blockmanager-rebuild-blknos-and-blklocs-l95"></a>[`BlockManager._rebuild_blknos_and_blklocs`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L95) (stub)
- [ ] <a id="internals-pyi-blockvaluesrefs-l97"></a>[`BlockValuesRefs`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L97) (stub)
- [ ] <a id="internals-pyi-blockvaluesrefs-new-l99"></a>[`BlockValuesRefs.__new__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L99) (stub)
- [ ] <a id="internals-pyi-blockvaluesrefs-add-reference-l100"></a>[`BlockValuesRefs.add_reference`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L100) (stub)
- [ ] <a id="internals-pyi-blockvaluesrefs-add-index-reference-l101"></a>[`BlockValuesRefs.add_index_reference`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L101) (stub)
- [ ] <a id="internals-pyi-blockvaluesrefs-has-reference-l102"></a>[`BlockValuesRefs.has_reference`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/internals.pyi#L102) (stub)

<a id="section-pandas-libs-interval-pyi"></a>

## `pandas/_libs/interval.pyi`

<a id="file-pandas-libs-interval-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi)

- [ ] <a id="interval-pyi-lengthdescriptor-l23"></a>[`_LengthDescriptor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L23) (stub)
- [ ] <a id="interval-pyi-lengthdescriptor-get-l25"></a>[`_LengthDescriptor.__get__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L25) (stub)
- [ ] <a id="interval-pyi-lengthdescriptor-get-l29"></a>[`_LengthDescriptor.__get__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L29) (stub)
- [ ] <a id="interval-pyi-middescriptor-l33"></a>[`_MidDescriptor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L33) (stub)
- [ ] <a id="interval-pyi-middescriptor-get-l35"></a>[`_MidDescriptor.__get__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L35) (stub)
- [ ] <a id="interval-pyi-middescriptor-get-l37"></a>[`_MidDescriptor.__get__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L37) (stub)
- [ ] <a id="interval-pyi-intervalmixin-l41"></a>[`IntervalMixin`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L41) (stub)
- [ ] <a id="interval-pyi-intervalmixin-closed-left-l43"></a>[`IntervalMixin.closed_left`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L43) (stub)
- [ ] <a id="interval-pyi-intervalmixin-closed-right-l45"></a>[`IntervalMixin.closed_right`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L45) (stub)
- [ ] <a id="interval-pyi-intervalmixin-open-left-l47"></a>[`IntervalMixin.open_left`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L47) (stub)
- [ ] <a id="interval-pyi-intervalmixin-open-right-l49"></a>[`IntervalMixin.open_right`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L49) (stub)
- [ ] <a id="interval-pyi-intervalmixin-is-empty-l51"></a>[`IntervalMixin.is_empty`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L51) (stub)
- [ ] <a id="interval-pyi-intervalmixin-check-closed-matches-l52"></a>[`IntervalMixin._check_closed_matches`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L52) (stub)
- [ ] <a id="interval-pyi-interval-l54"></a>[`Interval`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L54) (stub)
- [ ] <a id="interval-pyi-interval-left-l56"></a>[`Interval.left`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L56) (stub)
- [ ] <a id="interval-pyi-interval-right-l58"></a>[`Interval.right`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L58) (stub)
- [ ] <a id="interval-pyi-interval-closed-l60"></a>[`Interval.closed`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L60) (stub)
- [ ] <a id="interval-pyi-interval-init-l63"></a>[`Interval.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L63) (stub)
- [ ] <a id="interval-pyi-interval-hash-l69"></a>[`Interval.__hash__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L69) (stub)
- [ ] <a id="interval-pyi-interval-contains-l71"></a>[`Interval.__contains__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L71) (stub)
- [ ] <a id="interval-pyi-interval-contains-l75"></a>[`Interval.__contains__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L75) (stub)
- [ ] <a id="interval-pyi-interval-contains-l79"></a>[`Interval.__contains__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L79) (stub)
- [ ] <a id="interval-pyi-interval-add-l85"></a>[`Interval.__add__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L85) (stub)
- [ ] <a id="interval-pyi-interval-add-l89"></a>[`Interval.__add__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L89) (stub)
- [ ] <a id="interval-pyi-interval-add-l93"></a>[`Interval.__add__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L93) (stub)
- [ ] <a id="interval-pyi-interval-radd-l95"></a>[`Interval.__radd__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L95) (stub)
- [ ] <a id="interval-pyi-interval-radd-l99"></a>[`Interval.__radd__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L99) (stub)
- [ ] <a id="interval-pyi-interval-radd-l103"></a>[`Interval.__radd__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L103) (stub)
- [ ] <a id="interval-pyi-interval-sub-l105"></a>[`Interval.__sub__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L105) (stub)
- [ ] <a id="interval-pyi-interval-sub-l109"></a>[`Interval.__sub__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L109) (stub)
- [ ] <a id="interval-pyi-interval-sub-l113"></a>[`Interval.__sub__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L113) (stub)
- [ ] <a id="interval-pyi-interval-rsub-l115"></a>[`Interval.__rsub__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L115) (stub)
- [ ] <a id="interval-pyi-interval-rsub-l119"></a>[`Interval.__rsub__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L119) (stub)
- [ ] <a id="interval-pyi-interval-rsub-l123"></a>[`Interval.__rsub__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L123) (stub)
- [ ] <a id="interval-pyi-interval-mul-l125"></a>[`Interval.__mul__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L125) (stub)
- [ ] <a id="interval-pyi-interval-mul-l129"></a>[`Interval.__mul__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L129) (stub)
- [ ] <a id="interval-pyi-interval-rmul-l131"></a>[`Interval.__rmul__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L131) (stub)
- [ ] <a id="interval-pyi-interval-rmul-l135"></a>[`Interval.__rmul__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L135) (stub)
- [ ] <a id="interval-pyi-interval-truediv-l137"></a>[`Interval.__truediv__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L137) (stub)
- [ ] <a id="interval-pyi-interval-truediv-l141"></a>[`Interval.__truediv__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L141) (stub)
- [ ] <a id="interval-pyi-interval-floordiv-l143"></a>[`Interval.__floordiv__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L143) (stub)
- [ ] <a id="interval-pyi-interval-floordiv-l147"></a>[`Interval.__floordiv__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L147) (stub)
- [ ] <a id="interval-pyi-interval-overlaps-l148"></a>[`Interval.overlaps`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L148) (stub)
- [ ] <a id="interval-pyi-intervals-to-interval-bounds-l150"></a>[`intervals_to_interval_bounds`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L150) (stub)
- [ ] <a id="interval-pyi-intervaltree-l154"></a>[`IntervalTree`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L154) (stub)
- [ ] <a id="interval-pyi-intervaltree-init-l155"></a>[`IntervalTree.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L155) (stub)
- [ ] <a id="interval-pyi-intervaltree-mid-l163"></a>[`IntervalTree.mid`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L163) (stub)
- [ ] <a id="interval-pyi-intervaltree-length-l165"></a>[`IntervalTree.length`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L165) (stub)
- [ ] <a id="interval-pyi-intervaltree-get-indexer-l166"></a>[`IntervalTree.get_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L166) (stub)
- [ ] <a id="interval-pyi-intervaltree-get-indexer-non-unique-l167"></a>[`IntervalTree.get_indexer_non_unique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L167) (stub)
- [ ] <a id="interval-pyi-intervaltree-is-overlapping-l172"></a>[`IntervalTree.is_overlapping`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L172) (stub)
- [ ] <a id="interval-pyi-intervaltree-is-monotonic-increasing-l174"></a>[`IntervalTree.is_monotonic_increasing`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L174) (stub)
- [ ] <a id="interval-pyi-intervaltree-clear-mapping-l175"></a>[`IntervalTree.clear_mapping`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyi#L175) (stub)

<a id="section-pandas-libs-join-pyi"></a>

## `pandas/_libs/join.pyi`

<a id="file-pandas-libs-join-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/join.pyi)

- [ ] <a id="join-pyi-inner-join-l5"></a>[`inner_join`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/join.pyi#L5) (stub)
- [ ] <a id="join-pyi-left-outer-join-l11"></a>[`left_outer_join`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/join.pyi#L11) (stub)
- [ ] <a id="join-pyi-full-outer-join-l17"></a>[`full_outer_join`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/join.pyi#L17) (stub)
- [ ] <a id="join-pyi-ffill-indexer-l22"></a>[`ffill_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/join.pyi#L22) (stub)
- [ ] <a id="join-pyi-left-join-indexer-unique-l25"></a>[`left_join_indexer_unique`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/join.pyi#L25) (stub)
- [ ] <a id="join-pyi-left-join-indexer-l29"></a>[`left_join_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/join.pyi#L29) (stub)
- [ ] <a id="join-pyi-inner-join-indexer-l37"></a>[`inner_join_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/join.pyi#L37) (stub)
- [ ] <a id="join-pyi-outer-join-indexer-l45"></a>[`outer_join_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/join.pyi#L45) (stub)
- [ ] <a id="join-pyi-asof-join-backward-on-x-by-y-l53"></a>[`asof_join_backward_on_X_by_Y`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/join.pyi#L53) (stub)
- [ ] <a id="join-pyi-asof-join-forward-on-x-by-y-l62"></a>[`asof_join_forward_on_X_by_Y`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/join.pyi#L62) (stub)
- [ ] <a id="join-pyi-asof-join-nearest-on-x-by-y-l71"></a>[`asof_join_nearest_on_X_by_Y`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/join.pyi#L71) (stub)

<a id="section-pandas-libs-khash-pxd"></a>

## `pandas/_libs/khash.pxd`

<a id="file-pandas-libs-khash-pxd"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd)

- [ ] <a id="khash-pxd-are-equivalent-khcomplex128-t-l28"></a>[`are_equivalent_khcomplex128_t`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L28) (declaration)
- [ ] <a id="khash-pxd-are-equivalent-khcomplex64-t-l35"></a>[`are_equivalent_khcomplex64_t`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L35) (declaration)
- [ ] <a id="khash-pxd-are-equivalent-float64-t-l38"></a>[`are_equivalent_float64_t`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L38) (declaration)
- [ ] <a id="khash-pxd-are-equivalent-float32-t-l41"></a>[`are_equivalent_float32_t`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L41) (declaration)
- [ ] <a id="khash-pxd-kh-python-hash-func-l44"></a>[`kh_python_hash_func`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L44) (declaration)
- [ ] <a id="khash-pxd-kh-python-hash-equal-l45"></a>[`kh_python_hash_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L45) (declaration)
- [ ] <a id="khash-pxd-kh-destroy-pymap-l54"></a>[`kh_destroy_pymap`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L54) (declaration)
- [ ] <a id="khash-pxd-kh-clear-pymap-l55"></a>[`kh_clear_pymap`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L55) (declaration)
- [ ] <a id="khash-pxd-kh-get-pymap-l56"></a>[`kh_get_pymap`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L56) (declaration)
- [ ] <a id="khash-pxd-kh-resize-pymap-l57"></a>[`kh_resize_pymap`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L57) (declaration)
- [ ] <a id="khash-pxd-kh-put-pymap-l58"></a>[`kh_put_pymap`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L58) (declaration)
- [ ] <a id="khash-pxd-kh-del-pymap-l59"></a>[`kh_del_pymap`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L59) (declaration)
- [ ] <a id="khash-pxd-kh-exist-pymap-l61"></a>[`kh_exist_pymap`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L61) (declaration)
- [ ] <a id="khash-pxd-kh-destroy-pyset-l70"></a>[`kh_destroy_pyset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L70) (declaration)
- [ ] <a id="khash-pxd-kh-clear-pyset-l71"></a>[`kh_clear_pyset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L71) (declaration)
- [ ] <a id="khash-pxd-kh-get-pyset-l72"></a>[`kh_get_pyset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L72) (declaration)
- [ ] <a id="khash-pxd-kh-resize-pyset-l73"></a>[`kh_resize_pyset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L73) (declaration)
- [ ] <a id="khash-pxd-kh-put-pyset-l74"></a>[`kh_put_pyset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L74) (declaration)
- [ ] <a id="khash-pxd-kh-del-pyset-l75"></a>[`kh_del_pyset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L75) (declaration)
- [ ] <a id="khash-pxd-kh-exist-pyset-l77"></a>[`kh_exist_pyset`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L77) (declaration)
- [ ] <a id="khash-pxd-kh-strview-l85"></a>[`kh_strview`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L85) (declaration)
- [ ] <a id="khash-pxd-kh-destroy-str-l94"></a>[`kh_destroy_str`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L94) (declaration)
- [ ] <a id="khash-pxd-kh-clear-str-l95"></a>[`kh_clear_str`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L95) (declaration)
- [ ] <a id="khash-pxd-kh-get-str-l96"></a>[`kh_get_str`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L96) (declaration)
- [ ] <a id="khash-pxd-kh-resize-str-l97"></a>[`kh_resize_str`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L97) (declaration)
- [ ] <a id="khash-pxd-kh-put-str-l98"></a>[`kh_put_str`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L98) (declaration)
- [ ] <a id="khash-pxd-kh-del-str-l99"></a>[`kh_del_str`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L99) (declaration)
- [ ] <a id="khash-pxd-kh-exist-str-l101"></a>[`kh_exist_str`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L101) (declaration)
- [ ] <a id="khash-pxd-kh-put-str-starts-item-l109"></a>[`kh_put_str_starts_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L109) (declaration)
- [ ] <a id="khash-pxd-kh-get-str-starts-item-l111"></a>[`kh_get_str_starts_item`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L111) (declaration)
- [ ] <a id="khash-pxd-kh-destroy-str-starts-l113"></a>[`kh_destroy_str_starts`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L113) (declaration)
- [ ] <a id="khash-pxd-kh-resize-str-starts-l114"></a>[`kh_resize_str_starts`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L114) (declaration)
- [ ] <a id="khash-pxd-kh-destroy-strbox-l125"></a>[`kh_destroy_strbox`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L125) (declaration)
- [ ] <a id="khash-pxd-kh-clear-strbox-l126"></a>[`kh_clear_strbox`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L126) (declaration)
- [ ] <a id="khash-pxd-kh-get-strbox-l127"></a>[`kh_get_strbox`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L127) (declaration)
- [ ] <a id="khash-pxd-kh-resize-strbox-l128"></a>[`kh_resize_strbox`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L128) (declaration)
- [ ] <a id="khash-pxd-kh-put-strbox-l129"></a>[`kh_put_strbox`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L129) (declaration)
- [ ] <a id="khash-pxd-kh-del-strbox-l130"></a>[`kh_del_strbox`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L130) (declaration)
- [ ] <a id="khash-pxd-kh-exist-strbox-l132"></a>[`kh_exist_strbox`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L132) (declaration)
- [ ] <a id="khash-pxd-kh-needed-n-buckets-l134"></a>[`kh_needed_n_buckets`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/khash.pxd#L134) (declaration)

<a id="section-pandas-libs-lib-pxd"></a>

## `pandas/_libs/lib.pxd`

<a id="file-pandas-libs-lib-pxd"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pxd)

- [ ] <a id="lib-pxd-c-is-list-like-l4"></a>[`c_is_list_like`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pxd#L4) (declaration)
- [ ] <a id="lib-pxd-eq-na-compat-l6"></a>[`eq_NA_compat`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pxd#L6) (declaration)

<a id="section-pandas-libs-lib-pyi"></a>

## `pandas/_libs/lib.pyi`

<a id="file-pandas-libs-lib-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi)

- [ ] <a id="lib-pyi-nodefault-l30"></a>[`_NoDefault`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L30) (stub)
- [ ] <a id="lib-pyi-is-np-dtype-l39"></a>[`is_np_dtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L39) (stub)
- [ ] <a id="lib-pyi-item-from-zerodim-l40"></a>[`item_from_zerodim`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L40) (stub)
- [ ] <a id="lib-pyi-infer-dtype-l41"></a>[`infer_dtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L41) (stub)
- [ ] <a id="lib-pyi-is-iterator-l42"></a>[`is_iterator`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L42) (stub)
- [ ] <a id="lib-pyi-is-scalar-l43"></a>[`is_scalar`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L43) (stub)
- [ ] <a id="lib-pyi-is-list-like-l44"></a>[`is_list_like`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L44) (stub)
- [ ] <a id="lib-pyi-is-pyarrow-array-l45"></a>[`is_pyarrow_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L45) (stub)
- [ ] <a id="lib-pyi-is-decimal-l46"></a>[`is_decimal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L46) (stub)
- [ ] <a id="lib-pyi-is-complex-l47"></a>[`is_complex`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L47) (stub)
- [ ] <a id="lib-pyi-is-bool-l48"></a>[`is_bool`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L48) (stub)
- [ ] <a id="lib-pyi-is-integer-l49"></a>[`is_integer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L49) (stub)
- [ ] <a id="lib-pyi-is-int-or-none-l50"></a>[`is_int_or_none`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L50) (stub)
- [ ] <a id="lib-pyi-is-float-l51"></a>[`is_float`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L51) (stub)
- [ ] <a id="lib-pyi-is-interval-array-l52"></a>[`is_interval_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L52) (stub)
- [ ] <a id="lib-pyi-is-datetime64-array-l53"></a>[`is_datetime64_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L53) (stub)
- [ ] <a id="lib-pyi-is-timedelta-or-timedelta64-array-l54"></a>[`is_timedelta_or_timedelta64_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L54) (stub)
- [ ] <a id="lib-pyi-is-datetime-with-singletz-array-l57"></a>[`is_datetime_with_singletz_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L57) (stub)
- [ ] <a id="lib-pyi-is-time-array-l58"></a>[`is_time_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L58) (stub)
- [ ] <a id="lib-pyi-is-date-array-l59"></a>[`is_date_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L59) (stub)
- [ ] <a id="lib-pyi-is-datetime-array-l60"></a>[`is_datetime_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L60) (stub)
- [ ] <a id="lib-pyi-is-string-array-l61"></a>[`is_string_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L61) (stub)
- [ ] <a id="lib-pyi-is-float-array-l62"></a>[`is_float_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L62) (stub)
- [ ] <a id="lib-pyi-is-integer-array-l63"></a>[`is_integer_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L63) (stub)
- [ ] <a id="lib-pyi-is-integer-float-array-l64"></a>[`is_integer_float_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L64) (stub)
- [ ] <a id="lib-pyi-is-bool-array-l65"></a>[`is_bool_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L65) (stub)
- [ ] <a id="lib-pyi-first-non-numeric-l66"></a>[`first_non_numeric`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L66) (stub)
- [ ] <a id="lib-pyi-fast-multiget-l67"></a>[`fast_multiget`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L67) (stub)
- [ ] <a id="lib-pyi-fast-unique-multiple-list-gen-l72"></a>[`fast_unique_multiple_list_gen`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L72) (stub)
- [ ] <a id="lib-pyi-map-infer-l74"></a>[`map_infer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L74) (stub)
- [ ] <a id="lib-pyi-map-infer-l82"></a>[`map_infer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L82) (stub)
- [ ] <a id="lib-pyi-maybe-convert-objects-l90"></a>[`maybe_convert_objects`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L90) (stub)
- [ ] <a id="lib-pyi-maybe-convert-objects-l101"></a>[`maybe_convert_objects`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L101) (stub)
- [ ] <a id="lib-pyi-maybe-convert-objects-l112"></a>[`maybe_convert_objects`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L112) (stub)
- [ ] <a id="lib-pyi-maybe-convert-numeric-l123"></a>[`maybe_convert_numeric`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L123) (stub)
- [ ] <a id="lib-pyi-maybe-convert-numeric-l131"></a>[`maybe_convert_numeric`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L131) (stub)
- [ ] <a id="lib-pyi-ensure-string-array-l141"></a>[`ensure_string_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L141) (stub)
- [ ] <a id="lib-pyi-convert-nans-to-na-l148"></a>[`convert_nans_to_NA`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L148) (stub)
- [ ] <a id="lib-pyi-fast-zip-l151"></a>[`fast_zip`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L151) (stub)
- [ ] <a id="lib-pyi-to-object-array-tuples-l154"></a>[`to_object_array_tuples`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L154) (stub)
- [ ] <a id="lib-pyi-tuples-to-object-array-l155"></a>[`tuples_to_object_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L155) (stub)
- [ ] <a id="lib-pyi-to-object-array-l160"></a>[`to_object_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L160) (stub)
- [ ] <a id="lib-pyi-dicts-to-array-l161"></a>[`dicts_to_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L161) (stub)
- [ ] <a id="lib-pyi-maybe-booleans-to-slice-l162"></a>[`maybe_booleans_to_slice`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L162) (stub)
- [ ] <a id="lib-pyi-maybe-indices-to-slice-l165"></a>[`maybe_indices_to_slice`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L165) (stub)
- [ ] <a id="lib-pyi-is-all-arraylike-l169"></a>[`is_all_arraylike`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L169) (stub)
- [ ] <a id="lib-pyi-memory-usage-of-objects-l174"></a>[`memory_usage_of_objects`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L174) (stub)
- [ ] <a id="lib-pyi-map-infer-mask-l176"></a>[`map_infer_mask`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L176) (stub)
- [ ] <a id="lib-pyi-map-infer-mask-l186"></a>[`map_infer_mask`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L186) (stub)
- [ ] <a id="lib-pyi-generate-slices-l195"></a>[`generate_slices`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L195) (stub)
- [ ] <a id="lib-pyi-count-level-2d-l199"></a>[`count_level_2d`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L199) (stub)
- [ ] <a id="lib-pyi-get-level-sorter-l204"></a>[`get_level_sorter`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L204) (stub)
- [ ] <a id="lib-pyi-generate-bins-dt64-l208"></a>[`generate_bins_dt64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L208) (stub)
- [ ] <a id="lib-pyi-array-equivalent-object-l214"></a>[`array_equivalent_object`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L214) (stub)
- [ ] <a id="lib-pyi-has-infs-l218"></a>[`has_infs`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L218) (stub)
- [ ] <a id="lib-pyi-has-nans-l219"></a>[`has_nans`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L219) (stub)
- [ ] <a id="lib-pyi-all-nans-l220"></a>[`all_nans`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L220) (stub)
- [ ] <a id="lib-pyi-array-equivalent-float-l221"></a>[`array_equivalent_float`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L221) (stub)
- [ ] <a id="lib-pyi-array-equivalent-bytes-l225"></a>[`array_equivalent_bytes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L225) (stub)
- [ ] <a id="lib-pyi-has-only-ints-or-nan-l229"></a>[`has_only_ints_or_nan`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L229) (stub)
- [ ] <a id="lib-pyi-get-reverse-indexer-l230"></a>[`get_reverse_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L230) (stub)
- [ ] <a id="lib-pyi-is-bool-list-l234"></a>[`is_bool_list`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L234) (stub)
- [ ] <a id="lib-pyi-dtypes-all-equal-l235"></a>[`dtypes_all_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L235) (stub)
- [ ] <a id="lib-pyi-is-range-indexer-l236"></a>[`is_range_indexer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L236) (stub)
- [ ] <a id="lib-pyi-is-sequence-range-l240"></a>[`is_sequence_range`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L240) (stub)
- [ ] <a id="lib-pyi-has-sentinel-l244"></a>[`has_sentinel`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/lib.pyi#L244) (stub)

<a id="section-pandas-libs-missing-pxd"></a>

## `pandas/_libs/missing.pxd`

<a id="file-pandas-libs-missing-pxd"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pxd)

- [ ] <a id="missing-pxd-is-matching-na-l7"></a>[`is_matching_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pxd#L7) (declaration)
- [ ] <a id="missing-pxd-check-na-tuples-nonequal-l8"></a>[`check_na_tuples_nonequal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pxd#L8) (declaration)
- [ ] <a id="missing-pxd-checknull-l10"></a>[`checknull`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pxd#L10) (declaration)
- [ ] <a id="missing-pxd-isnaobj-l11"></a>[`isnaobj`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pxd#L11) (declaration)
- [ ] <a id="missing-pxd-is-null-datetime64-l13"></a>[`is_null_datetime64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pxd#L13) (declaration)
- [ ] <a id="missing-pxd-is-null-timedelta64-l14"></a>[`is_null_timedelta64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pxd#L14) (declaration)
- [ ] <a id="missing-pxd-checknull-with-nat-and-na-l15"></a>[`checknull_with_nat_and_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pxd#L15) (declaration)
- [ ] <a id="missing-pxd-c-natype-l17"></a>[`C_NAType`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pxd#L17) (class)

<a id="section-pandas-libs-missing-pyi"></a>

## `pandas/_libs/missing.pyi`

<a id="file-pandas-libs-missing-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pyi)

- [ ] <a id="missing-pyi-natype-l9"></a>[`NAType`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pyi#L9) (stub)
- [ ] <a id="missing-pyi-natype-new-l10"></a>[`NAType.__new__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pyi#L10) (stub)
- [ ] <a id="missing-pyi-is-matching-na-l14"></a>[`is_matching_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pyi#L14) (stub)
- [ ] <a id="missing-pyi-isposinf-scalar-l17"></a>[`isposinf_scalar`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pyi#L17) (stub)
- [ ] <a id="missing-pyi-isneginf-scalar-l18"></a>[`isneginf_scalar`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pyi#L18) (stub)
- [ ] <a id="missing-pyi-checknull-l19"></a>[`checknull`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pyi#L19) (stub)
- [ ] <a id="missing-pyi-isnaobj-l20"></a>[`isnaobj`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pyi#L20) (stub)
- [ ] <a id="missing-pyi-isna-string-l21"></a>[`isna_string`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pyi#L21) (stub)
- [ ] <a id="missing-pyi-is-numeric-na-l22"></a>[`is_numeric_na`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pyi#L22) (stub)
- [ ] <a id="missing-pyi-is-pdna-or-none-l23"></a>[`is_pdna_or_none`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/missing.pyi#L23) (stub)

<a id="section-pandas-libs-ops-pyi"></a>

## `pandas/_libs/ops.pyi`

<a id="file-pandas-libs-ops-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/ops.pyi)

- [ ] <a id="ops-pyi-scalar-compare-l20"></a>[`scalar_compare`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/ops.pyi#L20) (stub)
- [ ] <a id="ops-pyi-vec-compare-l25"></a>[`vec_compare`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/ops.pyi#L25) (stub)
- [ ] <a id="ops-pyi-scalar-binop-l30"></a>[`scalar_binop`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/ops.pyi#L30) (stub)
- [ ] <a id="ops-pyi-vec-binop-l35"></a>[`vec_binop`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/ops.pyi#L35) (stub)
- [ ] <a id="ops-pyi-maybe-convert-bool-l41"></a>[`maybe_convert_bool`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/ops.pyi#L41) (stub)
- [ ] <a id="ops-pyi-maybe-convert-bool-l48"></a>[`maybe_convert_bool`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/ops.pyi#L48) (stub)

<a id="section-pandas-libs-ops-dispatch-pyi"></a>

## `pandas/_libs/ops_dispatch.pyi`

<a id="file-pandas-libs-ops-dispatch-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/ops_dispatch.pyi)

- [ ] <a id="ops-dispatch-pyi-maybe-dispatch-ufunc-to-dunder-op-l7"></a>[`maybe_dispatch_ufunc_to_dunder_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/ops_dispatch.pyi#L7) (stub)

<a id="section-pandas-libs-parsers-pyi"></a>

## `pandas/_libs/parsers.pyi`

<a id="file-pandas-libs-parsers-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi)

- [ ] <a id="parsers-pyi-sanitize-objects-l27"></a>[`sanitize_objects`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L27) (stub)
- [ ] <a id="parsers-pyi-pendingstringcolumn-l32"></a>[`_PendingStringColumn`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L32) (stub)
- [ ] <a id="parsers-pyi-pendingstringcolumn-dtype-l34"></a>[`_PendingStringColumn.dtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L34) (stub)
- [ ] <a id="parsers-pyi-pendingstringcolumn-len-l35"></a>[`_PendingStringColumn.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L35) (stub)
- [ ] <a id="parsers-pyi-pendingstringcolumn-materialize-l36"></a>[`_PendingStringColumn.materialize`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L36) (stub)
- [ ] <a id="parsers-pyi-textreader-l38"></a>[`TextReader`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L38) (stub)
- [ ] <a id="parsers-pyi-textreader-init-l47"></a>[`TextReader.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L47) (stub)
- [ ] <a id="parsers-pyi-textreader-set-noconvert-l86"></a>[`TextReader.set_noconvert`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L86) (stub)
- [ ] <a id="parsers-pyi-textreader-remove-noconvert-l87"></a>[`TextReader.remove_noconvert`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L87) (stub)
- [ ] <a id="parsers-pyi-textreader-set-datetime-convert-l88"></a>[`TextReader.set_datetime_convert`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L88) (stub)
- [ ] <a id="parsers-pyi-textreader-close-l91"></a>[`TextReader.close`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L91) (stub)
- [ ] <a id="parsers-pyi-textreader-load-buffer-l92"></a>[`TextReader.load_buffer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L92) (stub)
- [ ] <a id="parsers-pyi-textreader-read-l93"></a>[`TextReader.read`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L93) (stub)
- [ ] <a id="parsers-pyi-textreader-read-low-memory-l94"></a>[`TextReader.read_low_memory`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L94) (stub)
- [ ] <a id="parsers-pyi-textreader-maybe-infer-categoricals-l95"></a>[`TextReader._maybe_infer_categoricals`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L95) (stub)
- [ ] <a id="parsers-pyi-maybe-upcast-l100"></a>[`_maybe_upcast`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/parsers.pyi#L100) (stub)

<a id="section-pandas-libs-portable-pxd"></a>

## `pandas/_libs/portable.pxd`

<a id="file-pandas-libs-portable-pxd"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/portable.pxd)

- [ ] <a id="portable-pxd-checked-add-l5"></a>[`checked_add`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/portable.pxd#L5) (declaration)
- [ ] <a id="portable-pxd-checked-sub-l6"></a>[`checked_sub`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/portable.pxd#L6) (declaration)
- [ ] <a id="portable-pxd-checked-mul-l7"></a>[`checked_mul`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/portable.pxd#L7) (declaration)
- [ ] <a id="portable-pxd-getdigit-ascii-l8"></a>[`getdigit_ascii`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/portable.pxd#L8) (declaration)

<a id="section-pandas-libs-properties-pyi"></a>

## `pandas/_libs/properties.pyi`

<a id="file-pandas-libs-properties-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/properties.pyi)

- [ ] <a id="properties-pyi-axisproperty-l19"></a>[`AxisProperty`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/properties.pyi#L19) (stub)
- [ ] <a id="properties-pyi-axisproperty-init-l21"></a>[`AxisProperty.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/properties.pyi#L21) (stub)
- [ ] <a id="properties-pyi-axisproperty-get-l23"></a>[`AxisProperty.__get__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/properties.pyi#L23) (stub)
- [ ] <a id="properties-pyi-axisproperty-get-l25"></a>[`AxisProperty.__get__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/properties.pyi#L25) (stub)
- [ ] <a id="properties-pyi-axisproperty-set-l26"></a>[`AxisProperty.__set__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/properties.pyi#L26) (stub)

<a id="section-pandas-libs-reshape-pyi"></a>

## `pandas/_libs/reshape.pyi`

<a id="file-pandas-libs-reshape-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/reshape.pyi)

- [ ] <a id="reshape-pyi-unstack-l5"></a>[`unstack`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/reshape.pyi#L5) (stub)
- [ ] <a id="reshape-pyi-explode-l13"></a>[`explode`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/reshape.pyi#L13) (stub)

<a id="section-pandas-libs-sas-pyi"></a>

## `pandas/_libs/sas.pyi`

<a id="file-pandas-libs-sas-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sas.pyi)

- [ ] <a id="sas-pyi-parser-l5"></a>[`Parser`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sas.pyi#L5) (stub)
- [ ] <a id="sas-pyi-parser-init-l6"></a>[`Parser.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sas.pyi#L6) (stub)
- [ ] <a id="sas-pyi-parser-read-l7"></a>[`Parser.read`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sas.pyi#L7) (stub)
- [ ] <a id="sas-pyi-parser-string-values-l8"></a>[`Parser.string_values`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sas.pyi#L8) (stub)
- [ ] <a id="sas-pyi-collect-page-subheaders-l10"></a>[`collect_page_subheaders`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sas.pyi#L10) (stub)

<a id="section-pandas-libs-sparse-pyi"></a>

## `pandas/_libs/sparse.pyi`

<a id="file-pandas-libs-sparse-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi)

- [ ] <a id="sparse-pyi-sparseindex-l11"></a>[`SparseIndex`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L11) (stub)
- [ ] <a id="sparse-pyi-sparseindex-init-l14"></a>[`SparseIndex.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L14) (stub)
- [ ] <a id="sparse-pyi-sparseindex-ngaps-l16"></a>[`SparseIndex.ngaps`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L16) (stub)
- [ ] <a id="sparse-pyi-sparseindex-nbytes-l18"></a>[`SparseIndex.nbytes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L18) (stub)
- [ ] <a id="sparse-pyi-sparseindex-indices-l20"></a>[`SparseIndex.indices`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L20) (stub)
- [ ] <a id="sparse-pyi-sparseindex-equals-l21"></a>[`SparseIndex.equals`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L21) (stub)
- [ ] <a id="sparse-pyi-sparseindex-lookup-l22"></a>[`SparseIndex.lookup`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L22) (stub)
- [ ] <a id="sparse-pyi-sparseindex-lookup-array-l23"></a>[`SparseIndex.lookup_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L23) (stub)
- [ ] <a id="sparse-pyi-sparseindex-to-int-index-l24"></a>[`SparseIndex.to_int_index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L24) (stub)
- [ ] <a id="sparse-pyi-sparseindex-to-block-index-l25"></a>[`SparseIndex.to_block_index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L25) (stub)
- [ ] <a id="sparse-pyi-sparseindex-intersect-l26"></a>[`SparseIndex.intersect`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L26) (stub)
- [ ] <a id="sparse-pyi-sparseindex-make-union-l27"></a>[`SparseIndex.make_union`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L27) (stub)
- [ ] <a id="sparse-pyi-intindex-l29"></a>[`IntIndex`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L29) (stub)
- [ ] <a id="sparse-pyi-intindex-init-l31"></a>[`IntIndex.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L31) (stub)
- [ ] <a id="sparse-pyi-blockindex-l35"></a>[`BlockIndex`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L35) (stub)
- [ ] <a id="sparse-pyi-blockindex-init-l39"></a>[`BlockIndex.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L39) (stub)
- [ ] <a id="sparse-pyi-blockindex-intersect-l44"></a>[`BlockIndex.intersect`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L44) (stub)
- [ ] <a id="sparse-pyi-blockindex-make-union-l45"></a>[`BlockIndex.make_union`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L45) (stub)
- [ ] <a id="sparse-pyi-make-mask-object-ndarray-l47"></a>[`make_mask_object_ndarray`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L47) (stub)
- [ ] <a id="sparse-pyi-get-blocks-l50"></a>[`get_blocks`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/sparse.pyi#L50) (stub)

<a id="section-pandas-libs-testing-pyi"></a>

## `pandas/_libs/testing.pyi`

<a id="file-pandas-libs-testing-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/testing.pyi)

- [ ] <a id="testing-pyi-assert-dict-equal-l8"></a>[`assert_dict_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/testing.pyi#L8) (stub)
- [ ] <a id="testing-pyi-assert-almost-equal-l11"></a>[`assert_almost_equal`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/testing.pyi#L11) (stub)

<a id="section-pandas-libs-tslib-pyi"></a>

## `pandas/_libs/tslib.pyi`

<a id="file-pandas-libs-tslib-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslib.pyi)

- [ ] <a id="tslib-pyi-format-array-from-datetime-l7"></a>[`format_array_from_datetime`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslib.pyi#L7) (stub)
- [ ] <a id="tslib-pyi-first-non-null-l14"></a>[`first_non_null`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslib.pyi#L14) (stub)
- [ ] <a id="tslib-pyi-array-to-datetime-l15"></a>[`array_to_datetime`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslib.pyi#L15) (stub)
- [ ] <a id="tslib-pyi-array-to-datetime-with-tz-l25"></a>[`array_to_datetime_with_tz`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/tslib.pyi#L25) (stub)

<a id="section-pandas-libs-util-pxd"></a>

## `pandas/_libs/util.pxd`

<a id="file-pandas-libs-util-pxd"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/util.pxd)


<a id="section-pandas-libs-writers-pyi"></a>

## `pandas/_libs/writers.pyi`

<a id="file-pandas-libs-writers-pyi"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/writers.pyi)

- [ ] <a id="writers-pyi-write-csv-rows-l5"></a>[`write_csv_rows`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/writers.pyi#L5) (stub)
- [ ] <a id="writers-pyi-convert-json-to-lines-l12"></a>[`convert_json_to_lines`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/writers.pyi#L12) (stub)
- [ ] <a id="writers-pyi-max-len-string-array-l13"></a>[`max_len_string_array`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/writers.pyi#L13) (stub)
- [ ] <a id="writers-pyi-word-len-l16"></a>[`word_len`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/writers.pyi#L16) (stub)
- [ ] <a id="writers-pyi-string-array-replace-from-nan-rep-l17"></a>[`string_array_replace_from_nan_rep`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/writers.pyi#L17) (stub)
