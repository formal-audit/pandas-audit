# `pandas.core.computation`

[All topics](../README.md) · [Source index](README.md) · [Locations](../interfaces/locations.csv) · [Audit guide](../guide.md)

Check inputs, return values, state, errors and callers. Follow a linked spelling to review its public behavior.

[pandas/core/computation/__init__.py](#section-pandas-core-computation-init-py) · [pandas/core/computation/align.py](#section-pandas-core-computation-align-py) · [pandas/core/computation/api.py](#section-pandas-core-computation-api-py) · [pandas/core/computation/check.py](#section-pandas-core-computation-check-py) · [pandas/core/computation/common.py](#section-pandas-core-computation-common-py) · [pandas/core/computation/engines.py](#section-pandas-core-computation-engines-py) · [pandas/core/computation/eval.py](#section-pandas-core-computation-eval-py) · [pandas/core/computation/expr.py](#section-pandas-core-computation-expr-py) · [pandas/core/computation/expressions.py](#section-pandas-core-computation-expressions-py) · [pandas/core/computation/ops.py](#section-pandas-core-computation-ops-py) · [pandas/core/computation/parsing.py](#section-pandas-core-computation-parsing-py) · [pandas/core/computation/pytables.py](#section-pandas-core-computation-pytables-py) · [pandas/core/computation/scope.py](#section-pandas-core-computation-scope-py)

<a id="section-pandas-core-computation-init-py"></a>

## `pandas/core/computation/__init__.py`

<a id="file-pandas-core-computation-init-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/__init__.py)


<a id="section-pandas-core-computation-align-py"></a>

## `pandas/core/computation/align.py`

<a id="file-pandas-core-computation-align-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/align.py)

- [ ] <a id="align-py-align-core-single-unary-op-l42"></a>[`_align_core_single_unary_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/align.py#L42) (function)
- [ ] <a id="align-py-zip-axes-from-type-l58"></a>[`_zip_axes_from_type`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/align.py#L58) (function)
- [ ] <a id="align-py-any-pandas-objects-l64"></a>[`_any_pandas_objects`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/align.py#L64) (function)
- [ ] <a id="align-py-filter-special-cases-l71"></a>[`_filter_special_cases`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/align.py#L71) (function)
- [ ] <a id="align-py-filter-special-cases-wrapper-l73"></a>[`_filter_special_cases.wrapper`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/align.py#L73) (nested)
- [ ] <a id="align-py-align-core-l90"></a>[`_align_core`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/align.py#L90) (function)
- [ ] <a id="align-py-align-terms-l152"></a>[`align_terms`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/align.py#L152) (function)
- [ ] <a id="align-py-reconstruct-object-l180"></a>[`reconstruct_object`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/align.py#L180) (function)

<a id="section-pandas-core-computation-api-py"></a>

## `pandas/core/computation/api.py`

<a id="file-pandas-core-computation-api-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/api.py)


<a id="section-pandas-core-computation-check-py"></a>

## `pandas/core/computation/check.py`

<a id="file-pandas-core-computation-check-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/check.py)

- [ ] <a id="check-py-warn-numexpr-blocked-l30"></a>[`warn_numexpr_blocked`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/check.py#L30) (function)

<a id="section-pandas-core-computation-common-py"></a>

## `pandas/core/computation/common.py`

<a id="file-pandas-core-computation-common-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/common.py)

- [ ] <a id="common-py-ensure-decoded-l17"></a>[`ensure_decoded`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/common.py#L17) (function)
- [ ] <a id="common-py-result-type-many-l26"></a>[`result_type_many`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/common.py#L26) (function)

<a id="section-pandas-core-computation-engines-py"></a>

## `pandas/core/computation/engines.py`

<a id="file-pandas-core-computation-engines-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/engines.py)

- [ ] <a id="engines-py-check-ne-builtin-clash-l30"></a>[`_check_ne_builtin_clash`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/engines.py#L30) (function)
- [ ] <a id="engines-py-abstractengine-l49"></a>[`AbstractEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/engines.py#L49) (class)
- [ ] <a id="engines-py-abstractengine-init-l54"></a>[`AbstractEngine.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/engines.py#L54) (method)
- [ ] <a id="engines-py-abstractengine-convert-l60"></a>[`AbstractEngine.convert`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/engines.py#L60) (method)
- [ ] <a id="engines-py-abstractengine-evaluate-l68"></a>[`AbstractEngine.evaluate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/engines.py#L68) (method)
- [ ] <a id="engines-py-abstractengine-is-aligned-l96"></a>[`AbstractEngine._is_aligned`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/engines.py#L96) (method)
- [ ] <a id="engines-py-abstractengine-evaluate-l100"></a>[`AbstractEngine._evaluate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/engines.py#L100) (method)
- [ ] <a id="engines-py-numexprengine-l110"></a>[`NumExprEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/engines.py#L110) (class)
- [ ] <a id="engines-py-numexprengine-evaluate-l115"></a>[`NumExprEngine._evaluate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/engines.py#L115) (method)
- [ ] <a id="engines-py-pythonengine-l127"></a>[`PythonEngine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/engines.py#L127) (class)
- [ ] <a id="engines-py-pythonengine-evaluate-l136"></a>[`PythonEngine.evaluate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/engines.py#L136) (method)
- [ ] <a id="engines-py-pythonengine-evaluate-l139"></a>[`PythonEngine._evaluate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/engines.py#L139) (method)

<a id="section-pandas-core-computation-eval-py"></a>

## `pandas/core/computation/eval.py`

<a id="file-pandas-core-computation-eval-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/eval.py)

- [ ] <a id="eval-py-check-engine-l42"></a>[`_check_engine`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/eval.py#L42) (function)
- [ ] <a id="eval-py-check-parser-l105"></a>[`_check_parser`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/eval.py#L105) (function)
- [ ] <a id="eval-py-check-resolvers-l124"></a>[`_check_resolvers`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/eval.py#L124) (function)
- [ ] <a id="eval-py-check-expression-l135"></a>[`_check_expression`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/eval.py#L135) (function)
- [ ] <a id="eval-py-convert-expression-l153"></a>[`_convert_expression`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/eval.py#L153) (function)
- [ ] <a id="eval-py-check-for-locals-l182"></a>[`_check_for_locals`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/eval.py#L182) (function)
- [ ] <a id="eval-py-eval-l201"></a>[`eval`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/eval.py#L201) (function) · [`pandas.eval`](../reference/general_functions.md#eval)

<a id="section-pandas-core-computation-expr-py"></a>

## `pandas/core/computation/expr.py`

<a id="file-pandas-core-computation-expr-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py)

- [ ] <a id="expr-py-rewrite-assign-l55"></a>[`_rewrite_assign`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L55) (function)
- [ ] <a id="expr-py-replace-booleans-l74"></a>[`_replace_booleans`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L74) (function)
- [ ] <a id="expr-py-replace-locals-l99"></a>[`_replace_locals`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L99) (function)
- [ ] <a id="expr-py-compose2-l125"></a>[`_compose2`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L125) (function)
- [ ] <a id="expr-py-compose2-lambda-12-l129"></a>[`_compose2.<lambda:12>`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L129) (lambda)
- [ ] <a id="expr-py-compose-l132"></a>[`_compose`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L132) (function)
- [ ] <a id="expr-py-preparse-l140"></a>[`_preparse`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L140) (function)
- [ ] <a id="expr-py-is-type-l177"></a>[`_is_type`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L177) (function)
- [ ] <a id="expr-py-is-type-lambda-12-l181"></a>[`_is_type.<lambda:12>`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L181) (lambda)
- [ ] <a id="expr-py-filter-nodes-l196"></a>[`_filter_nodes`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L196) (function)
- [ ] <a id="expr-py-node-not-implemented-l261"></a>[`_node_not_implemented`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L261) (function)
- [ ] <a id="expr-py-node-not-implemented-f-l266"></a>[`_node_not_implemented.f`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L266) (nested)
- [ ] <a id="expr-py-disallow-l278"></a>[`disallow`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L278) (function)
- [ ] <a id="expr-py-disallow-disallowed-l288"></a>[`disallow.disallowed`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L288) (nested)
- [ ] <a id="expr-py-op-maker-l302"></a>[`_op_maker`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L302) (function)
- [ ] <a id="expr-py-op-maker-f-l311"></a>[`_op_maker.f`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L311) (nested)
- [ ] <a id="expr-py-add-ops-l327"></a>[`add_ops`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L327) (function)
- [ ] <a id="expr-py-add-ops-f-l332"></a>[`add_ops.f`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L332) (nested)
- [ ] <a id="expr-py-baseexprvisitor-l348"></a>[`BaseExprVisitor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L348) (class)
- [ ] <a id="expr-py-baseexprvisitor-init-l401"></a>[`BaseExprVisitor.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L401) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-l408"></a>[`BaseExprVisitor.visit`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L408) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-module-l422"></a>[`BaseExprVisitor.visit_Module`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L422) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-expr-l428"></a>[`BaseExprVisitor.visit_Expr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L428) (method)
- [ ] <a id="expr-py-baseexprvisitor-rewrite-membership-op-l431"></a>[`BaseExprVisitor._rewrite_membership_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L431) (method)
- [ ] <a id="expr-py-baseexprvisitor-maybe-transform-eq-ne-l458"></a>[`BaseExprVisitor._maybe_transform_eq_ne`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L458) (method)
- [ ] <a id="expr-py-baseexprvisitor-maybe-downcast-constants-l466"></a>[`BaseExprVisitor._maybe_downcast_constants`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L466) (method)
- [ ] <a id="expr-py-baseexprvisitor-maybe-eval-l489"></a>[`BaseExprVisitor._maybe_eval`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L489) (method)
- [ ] <a id="expr-py-baseexprvisitor-maybe-evaluate-binop-l500"></a>[`BaseExprVisitor._maybe_evaluate_binop`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L500) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-binop-l540"></a>[`BaseExprVisitor.visit_BinOp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L540) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-unaryop-l545"></a>[`BaseExprVisitor.visit_UnaryOp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L545) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-name-l550"></a>[`BaseExprVisitor.visit_Name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L550) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-nameconstant-l554"></a>[`BaseExprVisitor.visit_NameConstant`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L554) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-num-l558"></a>[`BaseExprVisitor.visit_Num`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L558) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-constant-l561"></a>[`BaseExprVisitor.visit_Constant`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L561) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-str-l565"></a>[`BaseExprVisitor.visit_Str`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L565) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-list-l569"></a>[`BaseExprVisitor.visit_List`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L569) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-index-l575"></a>[`BaseExprVisitor.visit_Index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L575) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-subscript-l579"></a>[`BaseExprVisitor.visit_Subscript`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L579) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-slice-l612"></a>[`BaseExprVisitor.visit_Slice`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L612) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-assign-l626"></a>[`BaseExprVisitor.visit_Assign`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L626) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-attribute-l656"></a>[`BaseExprVisitor.visit_Attribute`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L656) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-call-l680"></a>[`BaseExprVisitor.visit_Call`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L680) (method)
- [ ] <a id="expr-py-baseexprvisitor-translate-in-l731"></a>[`BaseExprVisitor.translate_In`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L731) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-compare-l734"></a>[`BaseExprVisitor.visit_Compare`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L734) (method)
- [ ] <a id="expr-py-baseexprvisitor-try-visit-binop-l771"></a>[`BaseExprVisitor._try_visit_binop`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L771) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-boolop-l776"></a>[`BaseExprVisitor.visit_BoolOp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L776) (method)
- [ ] <a id="expr-py-baseexprvisitor-visit-boolop-visitor-l777"></a>[`BaseExprVisitor.visit_BoolOp.visitor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L777) (nested)
- [ ] <a id="expr-py-pandasexprvisitor-l796"></a>[`PandasExprVisitor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L796) (class)
- [ ] <a id="expr-py-pandasexprvisitor-init-l797"></a>[`PandasExprVisitor.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L797) (method)
- [ ] <a id="expr-py-pythonexprvisitor-l811"></a>[`PythonExprVisitor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L811) (class)
- [ ] <a id="expr-py-pythonexprvisitor-init-l812"></a>[`PythonExprVisitor.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L812) (method)
- [ ] <a id="expr-py-pythonexprvisitor-init-lambda-46-l813"></a>[`PythonExprVisitor.__init__.<lambda:46>`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L813) (lambda)
- [ ] <a id="expr-py-expr-l818"></a>[`Expr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L818) (class)
- [ ] <a id="expr-py-expr-init-l835"></a>[`Expr.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L835) (method)
- [ ] <a id="expr-py-expr-assigner-l851"></a>[`Expr.assigner`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L851) (method)
- [ ] <a id="expr-py-expr-call-l854"></a>[`Expr.__call__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L854) (method)
- [ ] <a id="expr-py-expr-repr-l857"></a>[`Expr.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L857) (method)
- [ ] <a id="expr-py-expr-len-l860"></a>[`Expr.__len__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L860) (method)
- [ ] <a id="expr-py-expr-parse-l863"></a>[`Expr.parse`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L863) (method)
- [ ] <a id="expr-py-expr-names-l870"></a>[`Expr.names`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expr.py#L870) (method)

<a id="section-pandas-core-computation-expressions-py"></a>

## `pandas/core/computation/expressions.py`

<a id="file-pandas-core-computation-expressions-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py)

- [ ] <a id="expressions-py-set-use-numexpr-l50"></a>[`set_use_numexpr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L50) (function)
- [ ] <a id="expressions-py-set-numexpr-threads-l70"></a>[`set_numexpr_threads`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L70) (function)
- [ ] <a id="expressions-py-evaluate-standard-l79"></a>[`_evaluate_standard`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L79) (function)
- [ ] <a id="expressions-py-evaluate-blocked-l88"></a>[`_evaluate_blocked`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L88) (function)
- [ ] <a id="expressions-py-can-use-numexpr-l97"></a>[`_can_use_numexpr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L97) (function)
- [ ] <a id="expressions-py-normalize-numexpr-result-l116"></a>[`normalize_numexpr_result`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L116) (function)
- [ ] <a id="expressions-py-evaluate-numexpr-l131"></a>[`_evaluate_numexpr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L131) (function)
- [ ] <a id="expressions-py-where-standard-l209"></a>[`_where_standard`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L209) (function)
- [ ] <a id="expressions-py-where-blocked-l214"></a>[`_where_blocked`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L214) (function)
- [ ] <a id="expressions-py-where-numexpr-l220"></a>[`_where_numexpr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L220) (function)
- [ ] <a id="expressions-py-has-bool-dtype-l242"></a>[`_has_bool_dtype`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L242) (function)
- [ ] <a id="expressions-py-bool-arith-fallback-l252"></a>[`_bool_arith_fallback`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L252) (function)
- [ ] <a id="expressions-py-evaluate-l270"></a>[`evaluate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L270) (function)
- [ ] <a id="expressions-py-where-l290"></a>[`where`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L290) (function)
- [ ] <a id="expressions-py-set-test-mode-l309"></a>[`set_test_mode`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L309) (function)
- [ ] <a id="expressions-py-store-test-result-l321"></a>[`_store_test_result`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L321) (function)
- [ ] <a id="expressions-py-get-test-result-l326"></a>[`get_test_result`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/expressions.py#L326) (function)

<a id="section-pandas-core-computation-ops-py"></a>

## `pandas/core/computation/ops.py`

<a id="file-pandas-core-computation-ops-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py)

- [ ] <a id="ops-py-term-l80"></a>[`Term`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L80) (class)
- [ ] <a id="ops-py-term-new-l81"></a>[`Term.__new__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L81) (method)
- [ ] <a id="ops-py-term-init-l88"></a>[`Term.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L88) (method)
- [ ] <a id="ops-py-term-local-name-l99"></a>[`Term.local_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L99) (method)
- [ ] <a id="ops-py-term-repr-l102"></a>[`Term.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L102) (method)
- [ ] <a id="ops-py-term-call-l105"></a>[`Term.__call__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L105) (method)
- [ ] <a id="ops-py-term-evaluate-l108"></a>[`Term.evaluate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L108) (method)
- [ ] <a id="ops-py-term-resolve-name-l111"></a>[`Term._resolve_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L111) (method)
- [ ] <a id="ops-py-term-update-l130"></a>[`Term.update`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L130) (method)
- [ ] <a id="ops-py-term-is-scalar-l149"></a>[`Term.is_scalar`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L149) (method)
- [ ] <a id="ops-py-term-type-l153"></a>[`Term.type`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L153) (method)
- [ ] <a id="ops-py-term-raw-l171"></a>[`Term.raw`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L171) (method)
- [ ] <a id="ops-py-term-is-datetime-l175"></a>[`Term.is_datetime`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L175) (method)
- [ ] <a id="ops-py-term-value-l184"></a>[`Term.value`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L184) (method)
- [ ] <a id="ops-py-term-value-l188"></a>[`Term.value`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L188) (method)
- [ ] <a id="ops-py-term-name-l192"></a>[`Term.name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L192) (method)
- [ ] <a id="ops-py-term-ndim-l196"></a>[`Term.ndim`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L196) (method)
- [ ] <a id="ops-py-constant-l200"></a>[`Constant`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L200) (class)
- [ ] <a id="ops-py-constant-resolve-name-l201"></a>[`Constant._resolve_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L201) (method)
- [ ] <a id="ops-py-constant-name-l205"></a>[`Constant.name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L205) (method)
- [ ] <a id="ops-py-constant-repr-l208"></a>[`Constant.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L208) (method)
- [ ] <a id="ops-py-op-l215"></a>[`Op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L215) (class)
- [ ] <a id="ops-py-op-init-l222"></a>[`Op.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L222) (method)
- [ ] <a id="ops-py-op-iter-l227"></a>[`Op.__iter__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L227) (method)
- [ ] <a id="ops-py-op-repr-l230"></a>[`Op.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L230) (method)
- [ ] <a id="ops-py-op-return-type-l239"></a>[`Op.return_type`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L239) (method)
- [ ] <a id="ops-py-op-has-invalid-return-type-l246"></a>[`Op.has_invalid_return_type`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L246) (method)
- [ ] <a id="ops-py-op-operand-types-l252"></a>[`Op.operand_types`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L252) (method)
- [ ] <a id="ops-py-op-is-scalar-l256"></a>[`Op.is_scalar`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L256) (method)
- [ ] <a id="ops-py-op-is-datetime-l260"></a>[`Op.is_datetime`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L260) (method)
- [ ] <a id="ops-py-in-l269"></a>[`_in`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L269) (function)
- [ ] <a id="ops-py-not-in-l285"></a>[`_not_in`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L285) (function)
- [ ] <a id="ops-py-is-term-l336"></a>[`is_term`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L336) (function)
- [ ] <a id="ops-py-binop-l340"></a>[`BinOp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L340) (class)
- [ ] <a id="ops-py-binop-init-l351"></a>[`BinOp.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L351) (method)
- [ ] <a id="ops-py-binop-call-l369"></a>[`BinOp.__call__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L369) (method)
- [ ] <a id="ops-py-binop-evaluate-l388"></a>[`BinOp.evaluate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L388) (method)
- [ ] <a id="ops-py-binop-convert-values-l437"></a>[`BinOp.convert_values`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L437) (method)
- [ ] <a id="ops-py-binop-convert-values-stringify-l442"></a>[`BinOp.convert_values.stringify`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L442) (nested)
- [ ] <a id="ops-py-binop-disallow-scalar-only-bool-ops-l470"></a>[`BinOp._disallow_scalar_only_bool_ops`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L470) (method)
- [ ] <a id="ops-py-unaryop-l497"></a>[`UnaryOp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L497) (class)
- [ ] <a id="ops-py-unaryop-init-l514"></a>[`UnaryOp.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L514) (method)
- [ ] <a id="ops-py-unaryop-call-l525"></a>[`UnaryOp.__call__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L525) (method)
- [ ] <a id="ops-py-unaryop-repr-l530"></a>[`UnaryOp.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L530) (method)
- [ ] <a id="ops-py-unaryop-return-type-l534"></a>[`UnaryOp.return_type`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L534) (method)
- [ ] <a id="ops-py-mathcall-l545"></a>[`MathCall`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L545) (class)
- [ ] <a id="ops-py-mathcall-init-l546"></a>[`MathCall.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L546) (method)
- [ ] <a id="ops-py-mathcall-call-l550"></a>[`MathCall.__call__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L550) (method)
- [ ] <a id="ops-py-mathcall-repr-l555"></a>[`MathCall.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L555) (method)
- [ ] <a id="ops-py-funcnode-l560"></a>[`FuncNode`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L560) (class)
- [ ] <a id="ops-py-funcnode-init-l561"></a>[`FuncNode.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L561) (method)
- [ ] <a id="ops-py-funcnode-call-l567"></a>[`FuncNode.__call__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/ops.py#L567) (method)

<a id="section-pandas-core-computation-parsing-py"></a>

## `pandas/core/computation/parsing.py`

<a id="file-pandas-core-computation-parsing-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/parsing.py)

- [ ] <a id="parsing-py-create-valid-python-identifier-l24"></a>[`create_valid_python_identifier`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/parsing.py#L24) (function)
- [ ] <a id="parsing-py-clean-backtick-quoted-toks-l82"></a>[`clean_backtick_quoted_toks`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/parsing.py#L82) (function)
- [ ] <a id="parsing-py-clean-column-name-l108"></a>[`clean_column_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/parsing.py#L108) (function)
- [ ] <a id="parsing-py-parsestate-l138"></a>[`ParseState`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/parsing.py#L138) (class)
- [ ] <a id="parsing-py-split-by-backtick-l145"></a>[`_split_by_backtick`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/parsing.py#L145) (function)
- [ ] <a id="parsing-py-tokenize-string-l223"></a>[`tokenize_string`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/parsing.py#L223) (function)

<a id="section-pandas-core-computation-pytables-py"></a>

## `pandas/core/computation/pytables.py`

<a id="file-pandas-core-computation-pytables-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py)

- [ ] <a id="pytables-py-pytablesscope-l58"></a>[`PyTablesScope`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L58) (class)
- [ ] <a id="pytables-py-pytablesscope-init-l63"></a>[`PyTablesScope.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L63) (method)
- [ ] <a id="pytables-py-term-l74"></a>[`Term`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L74) (class)
- [ ] <a id="pytables-py-term-new-l77"></a>[`Term.__new__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L77) (method)
- [ ] <a id="pytables-py-term-init-l84"></a>[`Term.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L84) (method)
- [ ] <a id="pytables-py-term-resolve-name-l87"></a>[`Term._resolve_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L87) (method)
- [ ] <a id="pytables-py-term-value-l103"></a>[`Term.value`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L103) (method)
- [ ] <a id="pytables-py-constant-l107"></a>[`Constant`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L107) (class)
- [ ] <a id="pytables-py-constant-init-l108"></a>[`Constant.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L108) (method)
- [ ] <a id="pytables-py-constant-resolve-name-l112"></a>[`Constant._resolve_name`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L112) (method)
- [ ] <a id="pytables-py-binop-l116"></a>[`BinOp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L116) (class)
- [ ] <a id="pytables-py-binop-init-l123"></a>[`BinOp.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L123) (method)
- [ ] <a id="pytables-py-binop-disallow-scalar-only-bool-ops-l129"></a>[`BinOp._disallow_scalar_only_bool_ops`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L129) (method)
- [ ] <a id="pytables-py-binop-prune-l132"></a>[`BinOp.prune`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L132) (method)
- [ ] <a id="pytables-py-binop-prune-pr-l144"></a>[`BinOp.prune.pr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L144) (nested)
- [ ] <a id="pytables-py-binop-conform-l185"></a>[`BinOp.conform`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L185) (method)
- [ ] <a id="pytables-py-binop-is-valid-l199"></a>[`BinOp.is_valid`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L199) (method)
- [ ] <a id="pytables-py-binop-is-in-table-l204"></a>[`BinOp.is_in_table`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L204) (method)
- [ ] <a id="pytables-py-binop-kind-l212"></a>[`BinOp.kind`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L212) (method)
- [ ] <a id="pytables-py-binop-meta-l217"></a>[`BinOp.meta`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L217) (method)
- [ ] <a id="pytables-py-binop-metadata-l222"></a>[`BinOp.metadata`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L222) (method)
- [ ] <a id="pytables-py-binop-ordered-l227"></a>[`BinOp.ordered`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L227) (method)
- [ ] <a id="pytables-py-binop-generate-l231"></a>[`BinOp.generate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L231) (method)
- [ ] <a id="pytables-py-binop-convert-value-l255"></a>[`BinOp.convert_value`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L255) (method)
- [ ] <a id="pytables-py-binop-convert-value-stringify-l261"></a>[`BinOp.convert_value.stringify`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L261) (nested)
- [ ] <a id="pytables-py-binop-convert-values-l356"></a>[`BinOp.convert_values`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L356) (method)
- [ ] <a id="pytables-py-filterbinop-l360"></a>[`FilterBinOp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L360) (class)
- [ ] <a id="pytables-py-filterbinop-repr-l363"></a>[`FilterBinOp.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L363) (method)
- [ ] <a id="pytables-py-filterbinop-invert-l368"></a>[`FilterBinOp.invert`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L368) (method)
- [ ] <a id="pytables-py-filterbinop-format-l378"></a>[`FilterBinOp.format`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L378) (method)
- [ ] <a id="pytables-py-filterbinop-evaluate-l383"></a>[`FilterBinOp.evaluate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L383) (method)
- [ ] <a id="pytables-py-filterbinop-generate-filter-op-l403"></a>[`FilterBinOp.generate_filter_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L403) (method)
- [ ] <a id="pytables-py-filterbinop-generate-filter-op-lambda-20-l405"></a>[`FilterBinOp.generate_filter_op.<lambda:20>`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L405) (lambda)
- [ ] <a id="pytables-py-filterbinop-generate-filter-op-lambda-20-l407"></a>[`FilterBinOp.generate_filter_op.<lambda:20>`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L407) (lambda)
- [ ] <a id="pytables-py-jointfilterbinop-l410"></a>[`JointFilterBinOp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L410) (class)
- [ ] <a id="pytables-py-jointfilterbinop-format-l411"></a>[`JointFilterBinOp.format`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L411) (method)
- [ ] <a id="pytables-py-jointfilterbinop-evaluate-l415"></a>[`JointFilterBinOp.evaluate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L415) (method)
- [ ] <a id="pytables-py-conditionbinop-l419"></a>[`ConditionBinOp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L419) (class)
- [ ] <a id="pytables-py-conditionbinop-repr-l420"></a>[`ConditionBinOp.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L420) (method)
- [ ] <a id="pytables-py-conditionbinop-invert-l423"></a>[`ConditionBinOp.invert`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L423) (method)
- [ ] <a id="pytables-py-conditionbinop-format-l432"></a>[`ConditionBinOp.format`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L432) (method)
- [ ] <a id="pytables-py-conditionbinop-evaluate-l437"></a>[`ConditionBinOp.evaluate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L437) (method)
- [ ] <a id="pytables-py-jointconditionbinop-l467"></a>[`JointConditionBinOp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L467) (class)
- [ ] <a id="pytables-py-jointconditionbinop-evaluate-l469"></a>[`JointConditionBinOp.evaluate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L469) (method)
- [ ] <a id="pytables-py-unaryop-l474"></a>[`UnaryOp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L474) (class)
- [ ] <a id="pytables-py-unaryop-prune-l475"></a>[`UnaryOp.prune`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L475) (method)
- [ ] <a id="pytables-py-pytablesexprvisitor-l494"></a>[`PyTablesExprVisitor`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L494) (class)
- [ ] <a id="pytables-py-pytablesexprvisitor-init-l498"></a>[`PyTablesExprVisitor.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L498) (method)
- [ ] <a id="pytables-py-pytablesexprvisitor-init-lambda-17-l505"></a>[`PyTablesExprVisitor.__init__.<lambda:17>`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L505) (lambda)
- [ ] <a id="pytables-py-pytablesexprvisitor-visit-unaryop-l508"></a>[`PyTablesExprVisitor.visit_UnaryOp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L508) (method)
- [ ] <a id="pytables-py-pytablesexprvisitor-visit-index-l518"></a>[`PyTablesExprVisitor.visit_Index`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L518) (method)
- [ ] <a id="pytables-py-pytablesexprvisitor-visit-assign-l521"></a>[`PyTablesExprVisitor.visit_Assign`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L521) (method)
- [ ] <a id="pytables-py-pytablesexprvisitor-visit-subscript-l527"></a>[`PyTablesExprVisitor.visit_Subscript`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L527) (method)
- [ ] <a id="pytables-py-pytablesexprvisitor-visit-attribute-l546"></a>[`PyTablesExprVisitor.visit_Attribute`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L546) (method)
- [ ] <a id="pytables-py-pytablesexprvisitor-translate-in-l570"></a>[`PyTablesExprVisitor.translate_In`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L570) (method)
- [ ] <a id="pytables-py-pytablesexprvisitor-rewrite-membership-op-l573"></a>[`PyTablesExprVisitor._rewrite_membership_op`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L573) (method)
- [ ] <a id="pytables-py-validate-where-l577"></a>[`_validate_where`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L577) (function)
- [ ] <a id="pytables-py-pytablesexpr-l604"></a>[`PyTablesExpr`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L604) (class)
- [ ] <a id="pytables-py-pytablesexpr-init-l636"></a>[`PyTablesExpr.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L636) (method)
- [ ] <a id="pytables-py-pytablesexpr-repr-l684"></a>[`PyTablesExpr.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L684) (method)
- [ ] <a id="pytables-py-pytablesexpr-evaluate-l689"></a>[`PyTablesExpr.evaluate`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L689) (method)
- [ ] <a id="pytables-py-termvalue-l709"></a>[`TermValue`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L709) (class)
- [ ] <a id="pytables-py-termvalue-init-l712"></a>[`TermValue.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L712) (method)
- [ ] <a id="pytables-py-termvalue-tostring-l721"></a>[`TermValue.tostring`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L721) (method)
- [ ] <a id="pytables-py-maybe-expression-l732"></a>[`maybe_expression`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/pytables.py#L732) (function)

<a id="section-pandas-core-computation-scope-py"></a>

## `pandas/core/computation/scope.py`

<a id="file-pandas-core-computation-scope-py"></a>[Source file](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py)

- [ ] <a id="scope-py-deepchainmap-l30"></a>[`DeepChainMap`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L30) (class)
- [ ] <a id="scope-py-deepchainmap-setitem-l37"></a>[`DeepChainMap.__setitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L37) (method)
- [ ] <a id="scope-py-deepchainmap-delitem-l44"></a>[`DeepChainMap.__delitem__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L44) (method)
- [ ] <a id="scope-py-ensure-scope-l58"></a>[`ensure_scope`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L58) (function)
- [ ] <a id="scope-py-replacer-l71"></a>[`_replacer`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L71) (function)
- [ ] <a id="scope-py-raw-hex-id-l87"></a>[`_raw_hex_id`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L87) (function)
- [ ] <a id="scope-py-get-pretty-string-l106"></a>[`_get_pretty_string`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L106) (function)
- [ ] <a id="scope-py-scope-l125"></a>[`Scope`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L125) (class)
- [ ] <a id="scope-py-scope-init-l152"></a>[`Scope.__init__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L152) (method)
- [ ] <a id="scope-py-scope-repr-l192"></a>[`Scope.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L192) (method)
- [ ] <a id="scope-py-scope-has-resolvers-l198"></a>[`Scope.has_resolvers`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L198) (method)
- [ ] <a id="scope-py-scope-resolve-l211"></a>[`Scope.resolve`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L211) (method)
- [ ] <a id="scope-py-scope-swapkey-l250"></a>[`Scope.swapkey`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L250) (method)
- [ ] <a id="scope-py-scope-get-vars-l275"></a>[`Scope._get_vars`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L275) (method)
- [ ] <a id="scope-py-scope-update-l292"></a>[`Scope._update`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L292) (method)
- [ ] <a id="scope-py-scope-add-tmp-l312"></a>[`Scope.add_tmp`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L312) (method)
- [ ] <a id="scope-py-scope-ntemps-l337"></a>[`Scope.ntemps`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L337) (method)
- [ ] <a id="scope-py-scope-full-scope-l342"></a>[`Scope.full_scope`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/computation/scope.py#L342) (method)
