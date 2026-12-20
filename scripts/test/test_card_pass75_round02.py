"""every girl row has exact file name and folder path"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round02(self) -> None:
        rows = contract_rows(contract_text(self))
        for girl in roster_ids():
            parts = rows[girl]
            self.assertEqual(parts[1], f"{girl}.jpg")
            self.assertEqual(parts[2], FOLDER_TEXT)
        self.assertIn(FOLDER_TEXT, contract_text(self))


if __name__ == "__main__":
    unittest.main(verbosity=2)
