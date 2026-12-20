"""Target 4 take then disconnect then rejoin keeps met girl, party and save with no double payment."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_disconnect_rejoin_no_double_pay(self) -> None:
        doc = report_text(self)
        start_met = {"mica": True}
        saved = disconnect_after_take("anwe", start_met, ["anwe", "mica"], {})
        self.assertTrue(saved["met"]["anwe"])
        self.assertEqual(saved["wallet"], {"shards": 25, "exp": 3})
        self.assertEqual(saved["party"], ["anwe", "mica"])
        again = rejoin(saved, "anwe")
        self.assertTrue(again["met"]["anwe"])
        self.assertEqual(again["wallet"], {"shards": 25, "exp": 3})
        self.assertEqual(again["party"], ["anwe", "mica"])
        self.assertEqual(again["reveals"], 0)
        self.assertIn("no double payment", doc.lower())
        self.assertIn("no lost girl", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
