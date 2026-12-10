import csv
from pathlib import Path
import unittest


class RuntimeStrings(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parents[1] / "erpnext_zh_hans/translations/zh.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            cls.translations = {(en, ctx): zh for en, zh, ctx in csv.reader(handle)}

    def test_error_messages_show_each_supplied_value(self):
        samples = [
            ("BOM 1 {0} and BOM 2 {1} should not be same", ["BOM-A", "BOM-B"]),
            ("Stock not available for Item {0} in Warehouse {1}.", ["PART-01", "WH-TEST"]),
            ("Row #{0}: Account {1} does not belong to company {2}", ["3", "ACCOUNT", "COMPANY"]),
            ("<li>Item {0} in row(s) {1} billed more than {2}</li>", ["PART-02", "2, 3", "250.00"]),
        ]
        for source, values in samples:
            with self.subTest(source=source):
                rendered = self.translations[source, ""].format(*values)
                for value in values:
                    self.assertIn(value, rendered)

    def test_percent_substitution_in_tax_message(self):
        value = self.translations["Please set Tax ID for the customer '%s'", ""]
        self.assertIn("CUSTOMER", value % "CUSTOMER")

    def test_orders_translate_item_table_in_its_own_context(self):
        for context in ("Purchase Order", "Purchase Invoice", "Sales Order"):
            self.assertEqual(self.translations["Items", context], "物料明细")


if __name__ == "__main__":
    unittest.main()
