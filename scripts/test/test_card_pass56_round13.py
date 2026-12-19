"""Pass 56 round 13: companions cards comment matches makecard fields."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass56_pin import *


class T(unittest.TestCase):
    def test_companions_cards_comment_matches_makecard_fields(self) -> None:
        comp = read(COMP)
        line = next(l for l in comp.splitlines() if l.startswith("local cards = {}"))
        self.assertNotIn("offset (CFrame)", line)
        ret = next(l for l in comp.splitlines() if l.strip().startswith("return { part = part"))
        for field in ("part", "gui", "slot", "girlId", "sig"):
            self.assertIn(field + " =", ret)
        self.assertNotIn("offset =", ret)


if __name__ == "__main__":
    unittest.main(verbosity=2)
