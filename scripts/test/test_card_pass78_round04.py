"""Pass 78 round 4: sheet says not to invent an id and how to fill the blank column."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_sheet_instructions(self) -> None:
        doc = upload_text(self).lower()
        self.assertIn("do not invent", doc)
        self.assertIn("roblox", doc)
        self.assertIn("digit", doc)
        self.assertIn("rbxassetid://", doc)
        self.assertIn("fill", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
