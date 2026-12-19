"""Card audit pass 41 round 03: rebuilt cards use contiguous 1-3 slots."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass41_pin import COMP, read


class T(unittest.TestCase):
    def test_contiguous_card_slots(self) -> None:
        src = read(COMP)
        block = src[src.index("local function rebuildCards()"):src.index("-- Pass 169")]
        self.assertIn("if girl and #cards < MAX_CARDS then", block)
        self.assertIn("local slot = #cards + 1", block)
        self.assertIn("table.insert(cards, makeCard(slot, girl))", block)
        self.assertNotIn("makeCard(i, girl)", block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
