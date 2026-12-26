# `pandas.Interval`

[All topics](../../README.md) · [Owner](../../reference/arrays.md#interval) · [Object index](../README.md) · [Audit guide](../../guide.md)

Check paired endpoints, ordering, closure, empty intervals and invalid reversed endpoints.

[Manual entries](#section-manual-entries) · [Protocols and hooks](#section-protocols-and-hooks)

<a id="section-manual-entries"></a>

## Manual entries

- [`pandas.Interval.closed`](../../reference/arrays.md#interval-closed)
- [`pandas.Interval.closed_left`](../../reference/arrays.md#interval-closed-left)
- [`pandas.Interval.closed_right`](../../reference/arrays.md#interval-closed-right)
- [`pandas.Interval.is_empty`](../../reference/arrays.md#interval-is-empty)
- [`pandas.Interval.left`](../../reference/arrays.md#interval-left)
- [`pandas.Interval.length`](../../reference/arrays.md#interval-length)
- [`pandas.Interval.mid`](../../reference/arrays.md#interval-mid)
- [`pandas.Interval.open_left`](../../reference/arrays.md#interval-open-left)
- [`pandas.Interval.open_right`](../../reference/arrays.md#interval-open-right)
- [`pandas.Interval.overlaps`](../../reference/arrays.md#interval-overlaps)
- [`pandas.Interval.right`](../../reference/arrays.md#interval-right)

<a id="section-protocols-and-hooks"></a>

## Protocols and hooks

- [ ] <a id="interval-add"></a>[`pandas.Interval.__add__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L541) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-array-priority"></a>[`pandas.Interval.__array_priority__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L399) Vary operand order and array priority. Check delegation, unsupported operands, label alignment and output dtype. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-contains"></a>[`pandas.Interval.__contains__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L497) Check the Python protocol on empty, missing and boundary inputs. Verify return type and exception behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-eq"></a>[`pandas.Interval.__eq__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L513) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-floordiv"></a>[`pandas.Interval.__floordiv__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L583) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-ge"></a>[`pandas.Interval.__ge__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L513) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-gt"></a>[`pandas.Interval.__gt__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L513) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-hash"></a>[`pandas.Interval.__hash__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L494) Check the Python protocol on empty, missing and boundary inputs. Verify return type and exception behavior. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-le"></a>[`pandas.Interval.__le__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L513) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-lt"></a>[`pandas.Interval.__lt__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L513) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-mul"></a>[`pandas.Interval.__mul__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L568) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-ne"></a>[`pandas.Interval.__ne__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L513) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-radd"></a>[`pandas.Interval.__radd__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L550) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-reduce"></a>[`pandas.Interval.__reduce__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L526) Round trip a trusted fixture. Compare class, metadata, dtype and missing values across supported protocols. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-repr"></a>[`pandas.Interval.__repr__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L530) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-rfloordiv"></a>[`pandas.Interval.__rfloordiv__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L303) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-rmul"></a>[`pandas.Interval.__rmul__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L573) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-rsub"></a>[`pandas.Interval.__rsub__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L303) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-rtruediv"></a>[`pandas.Interval.__rtruediv__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L303) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-setstate"></a>[`pandas.Interval.__setstate__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L47) Round trip a trusted fixture. Compare class, metadata, dtype and missing values across supported protocols. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-str"></a>[`pandas.Interval.__str__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L536) Check truncation, escaping, Unicode labels, missing values and the influence of display settings. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-sub"></a>[`pandas.Interval.__sub__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L559) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
- [ ] <a id="interval-truediv"></a>[`pandas.Interval.__truediv__`](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/_libs/interval.pyx#L578) Compare with elementwise arithmetic or comparison in operand order. Check promotion, missing data, reflected dispatch and mutation. [Test lead](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/scalar/interval/test_arithmetic.py#L12)
