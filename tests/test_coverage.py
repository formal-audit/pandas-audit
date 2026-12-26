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

    def test_missing_accessor(self):
        api = dict(self.index.api)
        del api["pandas.Series.str.contains"]
        with self.assertRaisesRegex(ValueError, "pandas.Series.str.contains"):
            check_coverage(ROOT, api, self.index.targets)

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
