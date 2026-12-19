"""Pass 44 round 09: card slots use the exact 700 px and 1280 px viewport limits."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_viewport_slots_thresholds(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local function cardViewportSlots(viewW): number", src)
        self.assertIn("local function partySlotLimit(viewW): number", src)
        wrapper = src[src.index("local function cardViewportSlots(viewW): number"):src.index("local function hideAllCards()")]
        self.assertIn("return partySlotLimit(viewW)", wrapper)
        block = src[src.index("local function partySlotLimit(viewW): number"):src.index("local function cardViewportLimit(): number")]
        for token in (
            "if w ~= w or w < 1 or w == math.huge then",
            "if w == -math.huge then",
            "if w < 700 then\n\t\treturn 1\n\tend",
            "if w < 1280 then\n\t\treturn 2\n\tend",
            "return MAX_CARDS",
        ):
            self.assertIn(token, block, token)
        self.assertLess(block.index("if w < 700 then"), block.index("if w < 1280 then"))
        self.assertLess(block.index("return 2"), block.index("return MAX_CARDS"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
