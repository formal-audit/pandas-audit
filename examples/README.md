# Runnable examples

[All topics](../README.md) · [Audit guide](../guide.md) · [Release setup](../release/README.md#reproduce) · [Fixture index](cases.csv)

Run these from the repository root in the [reference environment](../requirements.txt). The core checks need pandas, NumPy and timezone data. The extended examples use optional dependencies.

```sh
python3 examples/checks.py
MPLBACKEND=Agg python3 examples/checks.py --extended
python3 -m pytest -p no:cacheprovider examples/extension_suite.py
MPLBACKEND=Agg python3 examples/objects.py
MPLBACKEND=Agg python3 examples/results.py
python3 examples/trials.py
python3 examples/expressions.py
```

| Program | What to inspect |
| --- | --- |
| [checks.py](checks.py) | [Join pairs](checks.py#L36), [alignment](checks.py#L59), [write isolation](checks.py#L87), [nullable logic](checks.py#L104), [partitioned data](checks.py#L124), [window bounds](checks.py#L150), [wall times](checks.py#L175), [bin edges](checks.py#L193), text, SQLite, option restoration, worksheets, rendering, [Arrow conversion and mapping](checks.py#L333), [calendar rules](checks.py#L358), [hashability](checks.py#L381), [deferred columns](checks.py#L394), [handle ownership](checks.py#L445), [HDF chunks](checks.py#L464), [SAS metadata](checks.py#L492), [expanded text](checks.py#L525), [engineering notation](checks.py#L568) and [interchange buffers](checks.py#L593) |
| [extension_suite.py](extension_suite.py) | A subclass of [`BaseDtypeTests`](../objects/tests.extension.base/BaseDtypeTests.md) with `dtype`, `data` and `data_missing` fixtures for nullable integers |
| [objects.py](objects.py) | Classes, accessors, readers, writers, resamplers and intermediate objects behind the [instance map](../interfaces/instances.csv) |
| [results.py](results.py) | [Provider variants](../interfaces/intermediates.csv) for online windows, indexers, accessor backends, sparse storage, HDF tables, SQL callbacks and reader metadata |
| [expressions.py](expressions.py) | [Expression trials](../interfaces/expressions.csv) on fixed numeric and boolean columns for each registered parser and engine |
| [trials.py](trials.py) | [Selector outcomes](../interfaces/trials.csv) and [default CSV missing tokens](../interfaces/missing.csv) on small in-memory sources |

The assertion examples stop at a failed comparison and print CSV records for exercised contracts. The selector trials record returns, exception classes and warnings. For example, [time interpolation](../interfaces/modes/series.md#series-interpolate-method-time) requires a datetime index in the supplied fixtures. Compare `RangeIndex` and `DatetimeIndex` before deciding whether a failure contradicts the contract.

The fixtures construct their own inputs. They use in-memory streams, an isolated SQLite database, a memory-backed HDF store and a noninteractive plotting backend. The XPORT cards contain character data. The SAS7BDAT example stores numeric values with a field label. Compare each reader’s metadata with the records in [objects.py](objects.py). Each example tests a particular input and leaves review decisions to the [audit record](../guide.md#audit-record).
