# Audit guide

[All topics](README.md) · [Interface index](interfaces/README.md) · [Examples](examples/README.md) · [Public coverage](release/README.md#public-coverage)

## Choose a contract

Start from a call you can make. Use [reference order](README.md) for a systematic pass, [module pages](modules/README.md) for import paths and [object pages](objects/README.md) for properties, methods and accessors. The same public name can appear under different headings. A plain link leads to its review. An alias can have a separate checkbox when its own documentation or call contract warrants attention.

- Read the manual for preconditions and return semantics. Check [declarations](interfaces/calls.csv), [runtime parameters](interfaces/positions.csv), [overloads](interfaces/overloads.csv) and [exceptions](interfaces/exceptions.csv) separately.
- Choose a small input with an unambiguous expected answer. Use row identifiers independent of the join key, different labels and positions, a nonsquare frame or exact integer ticks. Compute expectations with Python lists, exact arithmetic, a calendar or an independent reader.
- Change one condition at a time. Include empty input, duplicate labels, nulls, representation limits, ties, permutations and a rejected argument. Cross dtype or engine boundaries when the implementation changes.
- Compare values, row order, axis names, dtype, mask and metadata. Inspect sharing and mutation of inputs and views. Record warnings and exceptions where they occur, including deferred work in an iterator or renderer.
- Trace each discrepancy to a [source location](interfaces/locations.csv). Use [test leads](interfaces/test-links.csv) to find existing cases. Verify the actual receiver and branch before relying on a lead.

## Trace a call

```sh
python3 audit.py 'pd.merge(left, right, on="k", how="left_anti")'
python3 audit.py --signature pd.merge
python3 audit.py --choices pd.merge --parameter how
python3 audit.py --returns pd.merge
python3 audit.py --source pd.merge
python3 audit.py --examples pd.merge
python3 audit.py --definitions _MergeOperation --limit 8
python3 audit.py --signature 'pd.col("value").sum()'
python3 audit.py --members 'pd.col("name").str'
python3 audit.py --members 'pd.read_json(source, lines=True, chunksize=32)'
python3 audit.py 'pd.read_sas("items.sas7bdat", iterator=True).columns[0].label'
python3 audit.py "df.__dataframe__().get_column(0).get_buffers()['data'][1][0].name"
```

The lookup parses syntax without executing it. It recognizes `pd`, `df`, `s`, `idx`, `mi`, `ts`, `gb`, `styler` and `store`. A short ambiguous name needs an owner such as `Series.mean`. Result inference uses [producer hints](interfaces/producers.csv). For example, a scalar selection on a frame usually produces a Series, but duplicate columns can change the result. Specify the full receiver when a hint does not match the input.

For [deferred columns](interfaces/deferred.md), compare the provider signatures with the object that the column label selects. The same expression can use `Series.sum` for a unique label and `DataFrame.sum` for a repeated one. The [provider table](interfaces/deferred.csv) links each expression to its binding and receiver.

A reader call with `iterator=True` or a chunk size opens its [streaming contract](interfaces/conditions.csv). For SAS, an explicit format takes priority over the file name. When the format cannot be inferred, `--members` includes XPORT and SAS7BDAT members. Other calls usually open the first matching argument value. Inspect `--contracts` on the owner for the other branches. For calls that take `**kwargs`, the [provider table](interfaces/forwarded.csv) distinguishes accepted arguments by branch, including time-based grouping and the default plotting backend. The spelling `(...)` in the [result checklist](interfaces/results.md) omits unrelated arguments. A value displayed as `...` denotes a callable or an argument supplied by the caller. Check [trials](interfaces/trials.csv) for the fixture and observed output.

| Lookup | Evidence |
| --- | --- |
| `--members`, `--protocols` | Module and class members, accessors, extension hooks, callback and indexing contracts |
| `--signature`, `--overloads`, `--choices` | Manual and runtime forms, literal alternatives, defaults and selectors |
| `--contracts`, `--returns` | Branches, output declarations, dependent results and tuple components |
| `--docs`, `--examples` | Reference placements, guide links, local checks and executed fixtures |
| `--source`, `--definitions` | Provider, binding, source page, classes, methods, nested definitions and declarations |
| `--tests`, `--references` | Release test leads and candidate callers |
| `--trials`, `--backends` | Engine, storage, runtime profile and selector observations |
| `--loops`, `--abi` | Kernel dispatch, compiled signatures, private capsules and native declarations |

## Review progress

The queue follows the reference tables, then supplemental names and behavioral contracts. Use `--names` to list matching rows, `--next` to resume after a name and `--status open` or `--status done` to filter by the Markdown marks. Use `--json` for structured output. `--all` includes compatibility paths, other visible names and private implementation contracts. [Definitions](implementation/README.md) have their own review marks.

```sh
python3 audit.py --public --status open --topic indexing --names --limit 8
python3 audit.py --scope exported --names --limit 5
python3 audit.py --scope protocol --search __from_arrow__ --names
python3 audit.py --group options --search max_rows --names
python3 audit.py --trials 'pd.eval("sin(x)")'
python3 audit.py --signature pd.Grouper --parameter closed
python3 audit.py --all --group loops --names --limit 5
python3 audit.py --definitions pandas/core/reshape/merge.py --status open --limit 5
```

Change `[ ]` to `[x]` on the owning line. Keep the anchor and review text intact. The CSV indexes point to the Markdown, and the checker accepts either case of the completion mark. A passing example covers only that input. Do not mark other choices, kernels or related spellings by implication.

<a id="audit-record"></a>

## Audit record

Record the following before closing a review.

| Field | What the reader needs |
| --- | --- |
| Contract | Qualified name, expression, page and anchor, parameter combination and expected behavior |
| Environment | Release, interpreter, NumPy, platform, dependencies, backend, relevant options and timezone |
| Input | Reproducer, construction order, shape, labels, dtypes, missing mask and any random seed |
| Expected | Independent calculation, reference, invariant or justified precision bound |
| Observed | Values, labels, metadata, mutation, warnings, exceptions and differences from a control |
| Evidence | Caller, dispatch branch, implementation, related tests and uncovered conditions |
| Decision | Supported behavior, reproducible mismatch or unresolved specification question, with the exact scope of the conclusion |

<a id="example-record"></a>

## Example record

[`pandas.merge`](reference/general_functions.md#merge) with `on="k"`, `how="inner"` and `sort=False` pairs equal keys, including null keys. The [local join check](examples/checks.py#L36) uses nullable `Int64` keys on the [reference profile](release/README.md). Each input has a separate column with its original row positions.

```python
left_keys = [3, None, 3, 7]
right_keys = [None, 3, 3, 4]
pairs = [(i, j) for i, x in enumerate(left_keys)
                for j, y in enumerate(right_keys) if x == y]
```

The expected ordered pairs are `[(0, 1), (0, 2), (1, 0), (2, 1), (2, 2)]`. The fixture checks that sequence directly. The [left anti join](interfaces/modes/general_functions.md#merge-how-left-anti) retains left position `3`. [One-to-one validation](interfaces/modes/general_functions.md#merge-validate-one-to-one) raises [`MergeError`](reference/testing.md#errors-mergeerror) on these repeated keys. See the [implementation](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/core/reshape/merge.py#L152) and [merge tests](https://github.com/pandas-dev/pandas/blob/v3.1.2/pandas/tests/reshape/merge/test_merge.py).

These comparisons establish the behavior for this fixture. Mixed key dtypes, multiple keys, index joins and other sort modes require separate evidence.
