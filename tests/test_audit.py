"""Lookup and review-state tests that run without pandas installed."""

from __future__ import annotations

import io
import json
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import audit
from auditlib.lookup import PUBLIC, Index, key, path, records, states
from auditlib.manifest import digest


class LookupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = Index()

    def assertLookup(self, expr, expected):
        row = self.index.resolve(expr)
        self.assertEqual(key(row), expected)
        self.assertIn(row["scope"], PUBLIC)
        self.assertIsInstance(self.index.done(row), bool)

    def test_calls(self):
        for expr, expected in {
            "pd": "pandas",
            "pd.DataFrame": "pandas.DataFrame",
            "hash(df)": "pandas.DataFrame.__hash__",
            "pd.tseries.api.offsets.MonthEnd.rollforward": "pandas.tseries.api.offsets.MonthEnd.rollforward",
            "pd.tseries.holiday.USLaborDay.dates(start, end)": "pandas.tseries.holiday.USLaborDay.dates",
            "pd.tseries.holiday.GoodFriday.dates": "pandas.tseries.holiday.GoodFriday.dates",
            "pd.api.extensions.no_default.name": "pandas.api.extensions.no_default.name",
            "df.loc[mask, 'v'] = values": "pandas.DataFrame.loc[key] = value",
            "df.loc(axis=1)": "pandas.DataFrame.loc.__call__",
            "df.loc[:, 'a'].mean()": "pandas.Series.mean",
            "s.iloc[0]": "pandas.Series.iloc[key]",
            "del df['unwanted']": "del pandas.DataFrame[key]",
            "s.str.contains('hi')": "pandas.Series.str.contains",
            "s.dt.isocalendar().day": "pandas.Series.dt.isocalendar().day",
            "next(df.items())[1]": "next(pandas.DataFrame.items())[1]",
            "1 < s": "pandas.Series.__gt__",
            "s & other": "pandas.Series.__and__",
            "df.groupby('k')['v'].sum()": "pandas.api.typing.SeriesGroupBy.sum",
            "df.groupby('k').agg('mean')": "pandas.api.typing.DataFrameGroupBy.agg('mean')",
            "df.groupby('k').plot.line()": "pandas.api.typing.DataFrameGroupBy.plot.line",
            "gb.nth[1:]": "pandas.api.typing.DataFrameGroupBy.nth[key]",
            "gb.nth(1)": "pandas.api.typing.DataFrameGroupBy.nth.__call__",
            "s.rolling(3).mean()": "pandas.api.typing.Rolling.mean",
            "s.ewm(alpha=0.5).online().mean(update=obs)": "pandas.api.typing.ExponentialMovingWindow.online().mean",
            "pd.merge(left, right, how='left_anti')": "pandas.merge(how='left_anti')",
            "pd.get_option('display.max_rows')": "pandas.options.display.max_rows",
            "pd.api.types.pandas_dtype('Int64')": "pandas.api.types.pandas_dtype('Int64')",
            "pd.tseries.frequencies.to_offset('D', is_period=True)": "pandas.tseries.frequencies.to_offset('D', is_period=True)",
            "pd.cut(x, 3, retbins=True)[1]": "pandas.cut(retbins=True)[1]",
            "pd.io.pytables.HDFStore.keys": "pandas.HDFStore.keys",
            "store.get_storer('sales').attrs": "pandas.HDFStore.get_storer().attrs",
            "store.select('k',chunksize=5).close()": "pandas.HDFStore.select(iterator=True).close",
            "pd.read_csv('a', chunksize=2).get_chunk()": "pandas.io.parsers.TextFileReader.get_chunk",
            "df.__dataframe__().get_column(0).get_buffers()['data'][0].ptr": "pandas.api.interchange.DataFrame.get_column().get_buffers()['data'][0].ptr",
        }.items():
            with self.subTest(expression=expr):
                self.assertLookup(expr, expected)

    def test_deferred_calls(self):
        for call, target in {
            "pd.col('s').str.title()": "pandas.api.typing.Expression.str.title",
            "(pd.col('v')+1).round(2)": "pandas.api.typing.Expression.round",
            "(pd.col('v')>0).sum()": "pandas.api.typing.Expression.sum",
            "pd.qcut(-pd.col('x'), 4)": "pandas.qcut(x=Expression)",
            "pd.col('v').str[0]": "pandas.api.typing.Expression.__getitem__",
            "pd.col('v').iloc[:3].sum()": "pandas.api.typing.Expression.sum",
            "pd.col('s').str.strip().str.upper()": "pandas.api.typing.Expression.str.upper",
            "pd.col('d').dt.year": "pandas.api.typing.Expression.dt.year",
            "pd.col('v').index.dtype": "pandas.Index.dtype",
            "pd.col('v').flags.allows_duplicate_labels": "pandas.Flags.allows_duplicate_labels",
            "pd.col('v').case_when(cases)": "pandas.api.typing.Expression.case_when",
            "pd.qcut(pd.col('x'), 4)": "pandas.qcut(x=Expression)",
            "pd.qcut(x=pd.col('v').abs(), q=2)": "pandas.qcut(x=Expression)",
        }.items():
            with self.subTest(call=call):
                self.assertLookup(call, target)
        item = self.index.resolve("pd.col('v').sum()")
        info = self.index.info(item)
        self.assertEqual(
            set(info["providers"]), {"pandas.Series.sum", "pandas.DataFrame.sum"}
        )
        self.assertEqual(info["binding"], "pandas.api.typing.Expression.__getattr__")
        for provider in info["providers"]:
            self.assertIn(provider + "(", info["signature"])
        self.assertEqual(
            {
                r["provider"]
                for r in self.index.view(item, "source")
                if r.get("record") == "deferred"
            },
            set(info["providers"]),
        )

    def test_reader_calls(self):
        sas7 = "pandas.io.sas.sas7bdat.SAS7BDATReader"
        xport = "pandas.io.sas.sas_xport.XportReader"
        for call, target in {
            "pd.read_sas('DATA.SAS7BDAT.gz', iterator=True).column_names": sas7
            + ".column_names",
            "pd.read_sas(f, chunksize=2).column_names": sas7 + ".column_names",
            "pd.read_sas(f, format='sas7bdat', chunksize=n).columns[0].label": sas7
            + ".columns[key].label",
            "pd.read_sas('data.sas7bdat', format='XPORT',iterator=True).get_chunk()": xport
            + ".get_chunk",
            "pd.read_sas('data.xpt',iterator=True).fields[0]['name']": xport
            + ".fields[key]['name']",
            "pd.read_sas(f, format='xport',iterator=True).file_info['created']": xport
            + ".file_info['created']",
            "pd.read_sas(f, iterator=True).handles.close()": "pandas.io.common.IOHandles.close",
            "pd.read_csv(f, engine='c', iterator=True)": "pandas.read_csv(iterator=True)",
            "pd.read_csv(f, iterator=True).handles.handle.read(2)": "pandas.io.common.IOHandles.handle.read",
            "pd.read_json(f,lines=True,chunksize=n)": "pandas.read_json(chunksize=...)",
            "pd.read_json(f,chunksize=n,lines=True).dtype_backend.name": "pandas.api.typing.JsonReader.dtype_backend.name",
            "pd.read_hdf(f, key='a',iterator=True).close()": "pandas.read_hdf(iterator=True).close",
            "pd.io.sql.SQLTable.pd_sql.run_transaction()": "pandas.io.sql.SQLTable.pd_sql.run_transaction",
            "pd.get_option('display.float_format')(num)": "pandas.options.display.float_format.__call__",
            "pd.get_option('display.float_format').accuracy": "pandas.options.display.float_format.accuracy",
        }.items():
            with self.subTest(call=call):
                self.assertLookup(call, target)

    def test_interchange_fields(self):
        base = "pandas.api.interchange.DataFrame"
        column = base + ".get_column()"
        aliases = (
            "df.__dataframe__().get_column(0)",
            "df.__dataframe__().get_column_by_name('v')",
            "df.__dataframe__().select_columns([0]).get_columns()[0]",
            "next(df.__dataframe__().get_chunks()).get_column(0)",
            "next(df.__dataframe__().get_column(0).get_chunks())",
            "df.__dataframe__().get_column(0).describe_categorical['categories']",
        )
        for row in records(self.index.root, "interfaces/interchange"):
            name = row["contract"]
            for alias in aliases if name.startswith(column) else (base,):
                query = name.replace(column, alias).replace(base, "df.__dataframe__()")
                with self.subTest(query=query):
                    self.assertLookup(query, name)
        self.assertLookup(
            "df.__dataframe__().metadata['pandas.index'].dtype", "pandas.Index.dtype"
        )
        dtype = self.index.resolve(aliases[1] + ".dtype[1]")
        self.assertNotIn("signature", self.index.info(dtype))
        item = self.index.resolve(aliases[0] + ".get_chunks()")
        self.assertIn("n_chunks", self.index.info(item)["signature"])
        self.assertTrue(
            any(
                row.get("provider", "").endswith(".PandasColumn.get_chunks")
                for row in self.index.view(item, "source")
            )
        )

    def test_invalid_and_ambiguous(self):
        with self.assertRaisesRegex(ValueError, "Ambiguous"):
            self.index.resolve("mean")
        with self.assertRaisesRegex(ValueError, "Unknown"):
            self.index.resolve("pd.mrege")
        with self.assertRaisesRegex(ValueError, "too long"):
            self.index.resolve("a" * 4097)

    def test_syntax_only(self):
        with patch("builtins.print") as output:
            self.assertLookup("df.mean(print('a'))", "pandas.DataFrame.mean")
            with self.assertRaises(ValueError):
                self.index.resolve("df.mean(); print('a')")
            output.assert_not_called()

    def test_members_and_hooks(self):
        for expr, mode, name in (
            ("pd", "members", "pandas.merge"),
            ("pd.col('v')", "members", "pandas.api.typing.Expression.sum"),
            ("pd.col('v').str", "members", "pandas.api.typing.Expression.str.title"),
            ("pd.col('v').index", "members", "pandas.Index.dtype"),
            (
                "pd.read_json(f, lines=True,chunksize=3)",
                "members",
                "pandas.api.typing.JsonReader.read",
            ),
            (
                "pd.read_sas(f,iterator=True)",
                "members",
                "pandas.io.sas.sas7bdat.SAS7BDATReader.column_names",
            ),
            (
                "pd.read_sas('a.xpt',iterator=True)",
                "members",
                "pandas.io.sas.sas_xport.XportReader.fields",
            ),
            (
                "pd.read_hdf(f, chunksize=2)",
                "members",
                "pandas.io.pytables.TableIterator.close",
            ),
            (
                "pd.read_csv(f,iterator=True).handles",
                "members",
                "pandas.io.common.IOHandles.close",
            ),
            (
                "pd.get_option('display.float_format')",
                "members",
                "pandas.options.display.float_format.__call__",
            ),
            ("idx.str.rsplit('-',expand=True)", "members", "pandas.MultiIndex.levels"),
            ("Series.str", "members", "pandas.Series.str.contains"),
            ("pd.tseries.api.offsets", "members", "pandas.tseries.api.offsets.Day"),
            ("pd.tseries.holiday.MO", "members", "pandas.tseries.holiday.MO.__call__"),
            (
                "pd.api.extensions.ExtensionArray",
                "protocols",
                "pandas.api.extensions.ExtensionArray.__arrow_array__",
            ),
            (
                "pd.api.extensions.ExtensionArray",
                "protocols",
                "pandas.api.extensions.ExtensionArray._HANDLED_TYPES",
            ),
            (
                "pd.api.extensions.ExtensionArray",
                "protocols",
                "pandas.api.extensions.ExtensionArray.__array_priority__",
            ),
            (
                "pd.api.extensions.ExtensionArray",
                "protocols",
                "pandas.api.extensions.ExtensionArray._cast_pointwise_result",
            ),
            (
                "pd.api.extensions.ExtensionDtype",
                "protocols",
                "pandas.api.extensions.ExtensionDtype._get_plot_converter",
            ),
            ("DataFrame.groupby", "members", "pandas.api.typing.DataFrameGroupBy.agg"),
            (
                "pd.api.extensions.ExtensionDtype",
                "protocols",
                "pandas.api.extensions.ExtensionDtype.__from_arrow__",
            ),
            (
                "s.ewm(alpha=0.5).online()",
                "members",
                "pandas.api.typing.ExponentialMovingWindow.online().reset",
            ),
        ):
            with self.subTest(expr=expr):
                rows = self.index.view(self.index.resolve(expr), mode)
                self.assertIn(name, {v.get("name") for v in rows})

    def test_protocol_provider(self):
        hook = self.index.resolve("pd.api.extensions.ExtensionArray.__arrow_array__")
        provider = self.index.resolve("pd.arrays.IntegerArray.__arrow_array__")
        details = self.index.info(hook)
        self.assertEqual(details["provider"], key(provider))
        self.assertEqual(details["signature"], self.index.info(provider)["signature"])
        self.assertNotEqual(path(hook), path(provider))
        rows = self.index.view(hook, "signature")
        self.assertTrue(any(r.get("symbol") == key(provider) for r in rows))

    def test_disabled_operator(self):
        item = self.index.resolve("hash(df)")
        self.assertEqual(item["availability"], "disabled")
        self.assertIn("TypeError", self.index.question(item))
        self.assertNotIn("signature", self.index.info(item))

    def test_evidence(self):
        merge = self.index.resolve("pd.merge")
        choices = list(self.index.view(merge, "choices", "validate"))
        self.assertIn("'one_to_one'", {v["value"] for v in choices})
        self.assertTrue(all(v["parameter"] == "validate" for v in choices))
        self.assertTrue(
            any(
                v.get("source", "").startswith("pandas/tests/")
                for v in self.index.view(merge, "tests")
            )
        )
        roll = self.index.resolve("s.rolling(3).mean()")
        self.assertTrue(
            any("roll_mean" in v["kernel"] for v in self.index.view(roll, "loops"))
        )
        online = self.index.resolve("s.ewm(alpha=0.5).online().mean()")
        self.assertIn("update", self.index.info(online)["signature"])
        self.assertTrue(
            all(
                "update" in v["signature"] for v in self.index.view(online, "signature")
            )
        )

    def test_behavior_report(self):
        report = (self.index.root / "interfaces/coverage.md").read_text(
            encoding="utf-8"
        )
        table = report.split("## Behavior checklists", 1)[1].split(
            "## Reference topics", 1
        )[0]
        found = set()
        parser = audit.parser()

        def select(scope, group):
            query = parser.parse_args([scope, "--group", group, "--names"])
            return {key(r) for r in self.index.select(query)}

        for line in table.splitlines():
            if not line.startswith("| ["):
                continue
            _, _, group, public, other, _ = line.split("|")
            group = group.strip(" `")
            found.add(group)
            with self.subTest(group=group):
                visible = select("--public", group)
                self.assertEqual(len(visible), int(public))
                self.assertEqual(len(select("--all", group) - visible), int(other))
        self.assertEqual(found, {row["group"] for row in self.index.targets.values()})

    def test_public_filter(self):
        query = audit.parser().parse_args(["--public", "--names"])
        visible = {key(r) for r in self.index.select(query)}
        self.assertSetEqual(
            visible,
            {
                name
                for name, row in self.index.entries.items()
                if row["scope"] in PUBLIC
            },
        )
        self.assertNotIn("pandas.DataFrame.from_csv", visible)
        self.assertIn("pandas.options", visible)
        self.assertIn("pandas.DataFrame.loc[key]", visible)
        self.assertIn("pandas.api.typing.aliases", visible)

    def test_review_text(self):
        for name, row in self.index.entries.items():
            question = self.index.question(row)
            self.assertTrue(question.endswith((".", "?")), name)
            self.assertNotIn("https://", question, name)

    def test_conditional_and_forwarded(self):
        item = self.index.resolve("pd.io.formats.style.Styler.cellstyle_map")
        self.assertEqual(item["availability"], "conditional")
        self.assertIn("assignment", item["origin"])
        grouper = self.index.resolve("pd.Grouper")
        records = self.index.view(grouper, "signature", "closed")
        self.assertTrue(
            any(row.get("provider") == "TimeGrouper.__init__" for row in records)
        )
        self.assertLookup(
            'df.eval("x",engine="python")', "pandas.DataFrame.eval(engine='python')"
        )
        self.assertLookup(
            'pd.Grouper(freq="D",closed="right")', "pandas.Grouper(closed='right')"
        )

    def test_expression_evidence(self):
        expr = self.index.resolve('df.eval("`two words` + y")')
        self.assertEqual(expr["group"], "expressions")
        self.assertIn("frame", self.index.question(expr))
        trials = list(self.index.view(expr, "trials"))
        self.assertTrue(any(row["outcome"] == "returned" for row in trials))
        self.assertTrue(any(row["outcome"] == "rejected" for row in trials))
        self.assertTrue(all(row["contract"] == key(expr) for row in trials))

    def test_command_output(self):
        out = io.StringIO()
        with redirect_stdout(out):
            audit.main(
                [
                    "--json",
                    "--names",
                    "--topic",
                    "reference/groupby",
                    "--kind",
                    "method",
                    "--limit",
                    "2",
                ]
            )
        rows = json.loads(out.getvalue())
        self.assertTrue(rows)
        self.assertLessEqual(len(rows), 2)
        self.assertTrue(
            all(row["checklist"].startswith("reference/groupby.md#") for row in rows)
        )


class ProgressTests(unittest.TestCase):
    def test_alias_and_separate_reviews(self):
        index = Index()
        alias = index.resolve("pd.offsets.MonthEnd.rollforward")
        primary = index.api[alias["progress"]]
        self.assertNotEqual(key(alias), key(primary))
        self.assertEqual(path(alias), path(primary))
        nested = index.resolve("pd.tseries.api.offsets.MonthEnd.rollforward")
        self.assertEqual(path(nested), path(primary))
        self.assertEqual(
            path(index.resolve("pd.tseries.holiday.USLaborDay.dates")),
            path(index.resolve("pd.tseries.holiday.Holiday.dates")),
        )
        self.assertNotEqual(
            path(index.resolve("DataFrame.aggregate")),
            path(index.resolve("DataFrame.agg")),
        )
        index.done(primary)
        for done in (False, True):
            index.pages[primary["page"]][primary["anchor"]] = done
            self.assertIs(index.done(alias), done)
            self.assertIs(index.done(primary), done)

    def test_manifest_and_marks(self):
        template = '- [ ] <a id="x"></a>Review this call.'
        for mark in "xX":
            done = template.replace("[ ]", f"[{mark}]")
            self.assertEqual(states(done), {"x": True})
            self.assertEqual(digest("page.md", template), digest("page.md", done))
            self.assertNotEqual(digest("page.csv", template), digest("page.csv", done))
        self.assertEqual(states(template), {"x": False})
        self.assertNotEqual(
            digest("page.md", template), digest("page.md", template + "!")
        )
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            states(template + "\n" + template)

    def test_next_skips_done(self):
        index = Index()
        selection = audit.parser().parse_args(["--next", "--topic", "reference/io"])
        queue = iter(index.select(selection))
        start, completed, following = next(queue), next(queue), next(queue)
        for row, state in ((start, False), (completed, True), (following, False)):
            index.done(row)
            index.pages[row["page"]][row["anchor"]] = state
        selection.symbol = key(start)
        with patch.object(audit, "Index", return_value=index):
            self.assertEqual(audit.execute(selection)["name"], key(following))

    def test_missing_review_fails(self):
        index = Index()
        row = index.resolve("pd.merge")
        index.pages[row["page"]] = {}
        with self.assertRaisesRegex(ValueError, "Missing review"):
            index.done(row)


if __name__ == "__main__":
    unittest.main()
