# `pandas._libs.src.parser`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/_libs/src/parser/fast_float_wrappers.cpp](#section-pandas-libs-src-parser-fast-float-wrappers-cpp) · [pandas/_libs/src/parser/io.c](#section-pandas-libs-src-parser-io-c) · [pandas/_libs/src/parser/pd_parser.c](#section-pandas-libs-src-parser-pd-parser-c) · [pandas/_libs/src/parser/tokenizer.cpp](#section-pandas-libs-src-parser-tokenizer-cpp)

<a id="section-pandas-libs-src-parser-fast-float-wrappers-cpp"></a>

## `pandas/_libs/src/parser/fast_float_wrappers.cpp`

<a id="file-pandas-libs-src-parser-fast-float-wrappers-cpp"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/fast_float_wrappers.cpp)

- [ ] <a id="fast-float-wrappers-cpp-fast-float-strtod-l11"></a>[`fast_float_strtod`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/fast_float_wrappers.cpp#L11) (cpp)
- [ ] <a id="fast-float-wrappers-cpp-try-parse-plain-double-l23"></a>[`try_parse_plain_double`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/fast_float_wrappers.cpp#L23) (cpp)

<a id="section-pandas-libs-src-parser-io-c"></a>

## `pandas/_libs/src/parser/io.c`

<a id="file-pandas-libs-src-parser-io-c"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/io.c)

- [ ] <a id="io-c-new-rd-source-l16"></a>[`new_rd_source`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/io.c#L16) (c)
- [ ] <a id="io-c-del-rd-source-l38"></a>[`del_rd_source`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/io.c#L38) (c)
- [ ] <a id="io-c-buffer-rd-bytes-l55"></a>[`buffer_rd_bytes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/io.c#L55) (c)

<a id="section-pandas-libs-src-parser-pd-parser-c"></a>

## `pandas/_libs/src/parser/pd_parser.c`

<a id="file-pandas-libs-src-parser-pd-parser-c"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/pd_parser.c)

- [ ] <a id="pd-parser-c-to-double-l14"></a>[`to_double`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/pd_parser.c#L14) (c)
- [ ] <a id="pd-parser-c-floatify-l28"></a>[`floatify`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/pd_parser.c#L28) (c)
- [ ] <a id="pd-parser-c-pandas-parser-destructor-l79"></a>[`pandas_parser_destructor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/pd_parser.c#L79) (c)
- [ ] <a id="pd-parser-c-pandas-parser-exec-l84"></a>[`pandas_parser_exec`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/pd_parser.c#L84) (c)
- [ ] <a id="pd-parser-c-pyinit-pandas-parser-l159"></a>[`PyInit_pandas_parser`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/pd_parser.c#L159) (c)

<a id="section-pandas-libs-src-parser-tokenizer-cpp"></a>

## `pandas/_libs/src/parser/tokenizer.cpp`

<a id="file-pandas-libs-src-parser-tokenizer-cpp"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp)

- [ ] <a id="tokenizer-cpp-has-builtin-l59"></a>[`__has_builtin`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L59) (macro)
- [ ] <a id="tokenizer-cpp-pandas-ctzll-l63"></a>[`pandas_ctzll`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L63) (cpp)
- [ ] <a id="tokenizer-cpp-pandas-ctz-l75"></a>[`pandas_ctz`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L75) (cpp)
- [ ] <a id="tokenizer-cpp-coliter-setup-l95"></a>[`coliter_setup`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L95) (cpp)
- [ ] <a id="tokenizer-cpp-free-if-not-null-l104"></a>[`free_if_not_null`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L104) (cpp)
- [ ] <a id="tokenizer-cpp-parser-set-error-msg-l115"></a>[`parser_set_error_msg`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L115) (cpp)
- [ ] <a id="tokenizer-cpp-parser-set-error-msgf-l123"></a>[`parser_set_error_msgf`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L123) (cpp)
- [ ] <a id="tokenizer-cpp-grow-buffer-l137"></a>[`grow_buffer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L137) (cpp)
- [ ] <a id="tokenizer-cpp-parser-set-default-options-l172"></a>[`parser_set_default_options`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L172) (cpp)
- [ ] <a id="tokenizer-cpp-parser-new-l207"></a>[`parser_new`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L207) (cpp)
- [ ] <a id="tokenizer-cpp-parser-clear-data-buffers-l209"></a>[`parser_clear_data_buffers`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L209) (cpp)
- [ ] <a id="tokenizer-cpp-parser-cleanup-l216"></a>[`parser_cleanup`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L216) (cpp)
- [ ] <a id="tokenizer-cpp-parser-init-l239"></a>[`parser_init`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L239) (cpp)
- [ ] <a id="tokenizer-cpp-parser-free-l304"></a>[`parser_free`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L304) (cpp)
- [ ] <a id="tokenizer-cpp-parser-del-l309"></a>[`parser_del`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L309) (cpp)
- [ ] <a id="tokenizer-cpp-make-stream-space-l311"></a>[`make_stream_space`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L311) (cpp)
- [ ] <a id="tokenizer-cpp-push-char-l373"></a>[`push_char`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L373) (cpp)
- [ ] <a id="tokenizer-cpp-end-field-l384"></a>[`end_field`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L384) (cpp)
- [ ] <a id="tokenizer-cpp-append-warning-l413"></a>[`append_warning`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L413) (cpp)
- [ ] <a id="tokenizer-cpp-parser-append-warningf-l438"></a>[`parser_append_warningf`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L438) (cpp)
- [ ] <a id="tokenizer-cpp-end-line-l448"></a>[`end_line`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L448) (cpp)
- [ ] <a id="tokenizer-cpp-parser-add-skiprow-l564"></a>[`parser_add_skiprow`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L564) (cpp)
- [ ] <a id="tokenizer-cpp-parser-set-skipfirstnrows-l584"></a>[`parser_set_skipfirstnrows`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L584) (cpp)
- [ ] <a id="tokenizer-cpp-parser-buffer-bytes-l591"></a>[`parser_buffer_bytes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L591) (cpp)
- [ ] <a id="tokenizer-cpp-push-char-l620"></a>[`PUSH_CHAR`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L620) (macro)
- [ ] <a id="tokenizer-cpp-end-field-l632"></a>[`END_FIELD`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L632) (macro)
- [ ] <a id="tokenizer-cpp-end-line-state-l640"></a>[`END_LINE_STATE`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L640) (macro)
- [ ] <a id="tokenizer-cpp-end-line-and-field-state-l652"></a>[`END_LINE_AND_FIELD_STATE`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L652) (macro)
- [ ] <a id="tokenizer-cpp-end-line-l667"></a>[`END_LINE`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L667) (macro)
- [ ] <a id="tokenizer-cpp-is-terminator-l669"></a>[`IS_TERMINATOR`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L669) (macro)
- [ ] <a id="tokenizer-cpp-is-quote-l671"></a>[`IS_QUOTE`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L671) (macro)
- [ ] <a id="tokenizer-cpp-is-carriage-l674"></a>[`IS_CARRIAGE`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L674) (macro)
- [ ] <a id="tokenizer-cpp-is-comment-char-l676"></a>[`IS_COMMENT_CHAR`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L676) (macro)
- [ ] <a id="tokenizer-cpp-is-escape-char-l678"></a>[`IS_ESCAPE_CHAR`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L678) (macro)
- [ ] <a id="tokenizer-cpp-is-skippable-space-l680"></a>[`IS_SKIPPABLE_SPACE`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L680) (macro)
- [ ] <a id="tokenizer-cpp-is-delimiter-l684"></a>[`IS_DELIMITER`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L684) (macro)
- [ ] <a id="tokenizer-cpp-token-cleanup-l687"></a>[`_TOKEN_CLEANUP`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L687) (macro)
- [ ] <a id="tokenizer-cpp-check-for-bom-l691"></a>[`CHECK_FOR_BOM`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L691) (macro)
- [ ] <a id="tokenizer-cpp-skip-this-line-l698"></a>[`skip_this_line`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L698) (cpp)
- [ ] <a id="tokenizer-cpp-fast-scan-simd-l724"></a>[`fast_scan_simd`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L724) (cpp)
- [ ] <a id="tokenizer-cpp-fast-scan-quoted-simd-l750"></a>[`fast_scan_quoted_simd`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L750) (cpp)
- [ ] <a id="tokenizer-cpp-fast-scan-simd-l769"></a>[`fast_scan_simd`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L769) (cpp)
- [ ] <a id="tokenizer-cpp-fast-scan-quoted-simd-l790"></a>[`fast_scan_quoted_simd`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L790) (cpp)
- [ ] <a id="tokenizer-cpp-block-movemask-l812"></a>[`block_movemask`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L812) (cpp)
- [ ] <a id="tokenizer-cpp-block-mask-pos-l816"></a>[`block_mask_pos`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L816) (cpp)
- [ ] <a id="tokenizer-cpp-block-mask-clear-l819"></a>[`block_mask_clear`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L819) (cpp)
- [ ] <a id="tokenizer-cpp-block-mask-test-l822"></a>[`block_mask_test`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L822) (cpp)
- [ ] <a id="tokenizer-cpp-block-mask-pos-l827"></a>[`block_mask_pos`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L827) (cpp)
- [ ] <a id="tokenizer-cpp-block-mask-clear-l828"></a>[`block_mask_clear`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L828) (cpp)
- [ ] <a id="tokenizer-cpp-block-mask-test-l831"></a>[`block_mask_test`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L831) (cpp)
- [ ] <a id="tokenizer-cpp-try-scan-block-l875"></a>[`try_scan_block`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L875) (cpp)
- [ ] <a id="tokenizer-cpp-try-scan-block-l896"></a>[`try_scan_block`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L896) (cpp)
- [ ] <a id="tokenizer-cpp-block-lane-finish-l931"></a>[`block_lane_finish`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L931) (cpp)
- [ ] <a id="tokenizer-cpp-block-after-line-l960"></a>[`block_after_line`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L960) (cpp)
- [ ] <a id="tokenizer-cpp-block-emit-boundaries-l1015"></a>[`block_emit_boundaries`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L1015) (cpp)
- [ ] <a id="tokenizer-cpp-block-fast-lane-l1087"></a>[`block_fast_lane`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L1087) (cpp)
- [ ] <a id="tokenizer-cpp-block-fast-lane-l1163"></a>[`block_fast_lane`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L1163) (cpp)
- [ ] <a id="tokenizer-cpp-tokenize-bytes-l1176"></a>[`tokenize_bytes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L1176) (cpp)
- [ ] <a id="tokenizer-cpp-parser-handle-eof-l1769"></a>[`parser_handle_eof`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L1769) (cpp)
- [ ] <a id="tokenizer-cpp-parser-consume-rows-l1807"></a>[`parser_consume_rows`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L1807) (cpp)
- [ ] <a id="tokenizer-cpp-next-pow2-l1873"></a>[`_next_pow2`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L1873) (cpp)
- [ ] <a id="tokenizer-cpp-parser-trim-buffers-l1880"></a>[`parser_trim_buffers`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L1880) (cpp)
- [ ] <a id="tokenizer-cpp-tokenize-helper-l1936"></a>[`_tokenize_helper`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L1936) (cpp)
- [ ] <a id="tokenizer-cpp-tokenize-nrows-l1983"></a>[`tokenize_nrows`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L1983) (cpp)
- [ ] <a id="tokenizer-cpp-tokenize-all-rows-l1988"></a>[`tokenize_all_rows`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L1988) (cpp)
- [ ] <a id="tokenizer-cpp-to-boolean-l2007"></a>[`to_boolean`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L2007) (cpp)
- [ ] <a id="tokenizer-cpp-parse-special-float-l2019"></a>[`parse_special_float`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L2019) (cpp)
- [ ] <a id="tokenizer-cpp-precise-xstrtod-with-end-l2082"></a>[`precise_xstrtod_with_end`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L2082) (cpp)
- [ ] <a id="tokenizer-cpp-precise-xstrtod-l2315"></a>[`precise_xstrtod`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L2315) (cpp)
- [ ] <a id="tokenizer-cpp-uint-state-init-l2325"></a>[`uint_state_init`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L2325) (cpp)
- [ ] <a id="tokenizer-cpp-uint64-conflict-l2331"></a>[`uint64_conflict`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L2331) (cpp)
- [ ] <a id="tokenizer-cpp-copy-number-without-tsep-l2342"></a>[`copy_number_without_tsep`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L2342) (cpp)
- [ ] <a id="tokenizer-cpp-swar-try-parse-int64-l2379"></a>[`swar_try_parse_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L2379) (cpp)
- [ ] <a id="tokenizer-cpp-str-to-int64-l2411"></a>[`str_to_int64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L2411) (cpp)
- [ ] <a id="tokenizer-cpp-str-to-uint64-l2500"></a>[`str_to_uint64`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/src/parser/tokenizer.cpp#L2500) (cpp)
