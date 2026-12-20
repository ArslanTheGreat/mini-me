"""one plain look sentence for every girl"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round04(self) -> None:
        rows = contract_rows(contract_text(self))
        for girl in roster_ids():
            look = rows[girl][7]
            self.assertTrue(look.endswith("."), girl)
            self.assertEqual(look.count("."), 1, f"{girl} needs one plain sentence")
            self.assertGreaterEqual(len(look.split()), 6, girl)
            self.assertNotIn("`", look)
            self.assertNotIn("<", look)


if __name__ == "__main__":
    unittest.main(verbosity=2)
