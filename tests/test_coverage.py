"""Cross-check the committed tables and reject gaps in the public map."""

from __future__ import annotations

import io
import unittest
from contextlib import redirect_stdout

from auditlib.lookup import PUBLIC, Index, records
from auditlib.model import ROOT
from auditlib.questions import prompts
from auditlib.reference import inventory
from auditlib.validate import check_coverage, validate


class CoverageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = Index()

    def test_release_evidence(self):
        with redirect_stdout(io.StringIO()):
            validate()

    def test_missing_export(self):
        api = dict(self.index.api)
        del api["pandas.DataFrame"]
        with self.assertRaisesRegex(ValueError, "pandas.DataFrame"):
            check_coverage(ROOT, api, self.index.targets)

    def test_missing_recursive_export(self):
        api = dict(self.index.api)
        del api["pandas.tseries.api.offsets.Day"]
        with self.assertRaisesRegex(ValueError, "tseries.api.offsets.Day"):
            check_coverage(ROOT, api, self.index.targets)

    def test_missing_value_member(self):
        api = dict(self.index.api)
        del api["pandas.tseries.holiday.USLaborDay.dates"]
        with self.assertRaisesRegex(ValueError, "Missing exported object member"):
            check_coverage(ROOT, api, self.index.targets)

    def test_missing_optional_protocol(self):
        targets = dict(self.index.targets)
        del targets["pandas.api.extensions.ExtensionArray.__arrow_array__"]
        with self.assertRaisesRegex(ValueError, "Missing extension contract"):
            check_coverage(ROOT, self.index.api, targets)

    def test_missing_deferred_attribute(self):
        targets = dict(self.index.targets)
        del targets["pandas.api.typing.Expression.str.title"]
        with self.assertRaisesRegex(ValueError, "Missing deferred binding"):
            check_coverage(ROOT, self.index.api, targets)

    def test_missing_interchange_dtype(self):
        targets = dict(self.index.targets)
        del targets[
            "pandas.api.interchange.DataFrame.get_column().get_buffers()['offsets'][1][0]"
        ]
        with self.assertRaisesRegex(ValueError, "Interchange fields"):
            check_coverage(ROOT, self.index.api, targets)

    def test_missing_callback_database_method(self):
        targets = dict(self.index.targets)
        del targets["pandas.io.sql.SQLTable.pd_sql.run_transaction"]
        with self.assertRaisesRegex(ValueError, "Missing result member"):
            check_coverage(ROOT, self.index.api, targets)

    def test_reader_provider(self):
        targets = dict(self.index.targets)
        name = "pandas.read_sas(format='sas7bdat', iterator=True)"
        targets[name] = {
            **targets[name],
            "target": "pandas.io.sas.sas_xport.XportReader",
        }
        with self.assertRaisesRegex(ValueError, "Conditional provider"):
            check_coverage(ROOT, self.index.api, targets)

    def test_missing_extension_test(self):
        api = dict(self.index.api)
        del api["pandas.tests.extension.base.BaseDtypeTests.test_name"]
        with self.assertRaisesRegex(ValueError, "Extension testing paths"):
            check_coverage(ROOT, api, self.index.targets)

    def test_extension_fixtures(self):
        rows = {r["symbol"]: r for r in records(ROOT, "interfaces/extension-tests")}
        base = "pandas.tests.extension.base."
        self.assertEqual(
            rows[base + "ExtensionTests.test_name"]["progress"],
            base + "BaseDtypeTests.test_name",
        )
        self.assertEqual(
            rows["pandas.tests.extension.conftest.dtype"]["role"],
            "required fixture",
        )
        item = rows[base + "BaseSetitemTests.test_setitem_integer_with_missing_raises"]
        self.assertEqual(item["fixture_names"], "data")
        self.assertIn("box_in_series", item["parametrized"].split())
        self.assertEqual(
            rows[base + "BasePlottingTests.test_plot_on_y_axis"]["class_fixtures"],
            "plot_data",
        )

    def test_missing_accessor(self):
        api = dict(self.index.api)
        del api["pandas.Series.str.contains"]
        with self.assertRaisesRegex(ValueError, "pandas.Series.str.contains"):
            check_coverage(ROOT, api, self.index.targets)

    def test_excluded_inherited_method(self):
        api = dict(self.index.api)
        name = "pandas.RangeIndex.to_numpy"
        api[name] = {**api[name], "scope": "exposed"}
        with self.assertRaisesRegex(ValueError, name):
            check_coverage(ROOT, api, self.index.targets)

    def test_excluded_choice(self):
        targets = dict(self.index.targets)
        name = "pandas.merge(how='left')"
        targets[name] = {**targets[name], "scope": "exposed"}
        with self.assertRaisesRegex(ValueError, "Choice scope"):
            check_coverage(ROOT, self.index.api, targets)

    def test_missing_result_member(self):
        targets = dict(self.index.targets)
        del targets["pandas.api.typing.ExponentialMovingWindow.online().mean"]
        with self.assertRaisesRegex(ValueError, "Missing result member"):
            check_coverage(ROOT, self.index.api, targets)

    def test_missing_setting(self):
        targets = dict(self.index.targets)
        del targets["pandas.options.display.max_rows"]
        with self.assertRaisesRegex(ValueError, "display.max_rows"):
            check_coverage(ROOT, self.index.api, targets)

    def test_public_resolution(self):
        for row in self.index.api.values():
            if row["scope"] in PUBLIC:
                self.assertTrue(row["source"], row["symbol"])
                self.assertNotEqual(row["availability"], "unresolved", row["symbol"])
        for table in (
            "interfaces/exports",
            "interfaces/manual",
            "interfaces/class-tables",
            "release/api-tests",
        ):
            for row in records(ROOT, table):
                item = self.index.resolve(row["symbol"])
                self.assertIn(item["scope"], PUBLIC)
                self.assertIsInstance(self.index.done(item), bool)

    def test_public_providers(self):
        definitions = {r["symbol"] for r in records(ROOT, "interfaces/intermediates")}
        self.assertTrue(
            {
                "pandas.Series.dt",
                "pandas.arrays.SparseArray.sp_index",
                "pandas.HDFStore.get_storer",
            }.issubset(definitions)
        )
        providers = {
            r["variant"]
            for r in records(ROOT, "interfaces/intermediates")
            if r["symbol"] == "pandas.arrays.SparseArray.sp_index"
        }
        self.assertTrue({"integer", "block"}.issubset(providers))

    def test_prompts_are_unambiguous(self):
        rules = prompts()
        self.assertNotEqual(rules["copy"], rules["HDFStore.copy"])
        self.assertNotEqual(rules["copy"], rules["clipboard.copy"])

    def test_unknown_inventory_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "objects.inv"):
            list(inventory(b"unrelated inventory"))


if __name__ == "__main__":
    unittest.main()
