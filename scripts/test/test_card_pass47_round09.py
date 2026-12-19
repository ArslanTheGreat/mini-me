"""Pass 47 round 09: Viewport slot limit is one consistent helper for redraw and every frame at 320, 1280 and 1920."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass47_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_viewport_slot_limit(self):
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local function partySlotLimit(viewW)", src)
        self.assertIn("local function cardViewportLimit(): number\n\treturn partySlotLimit()\nend", src)
        self.assertIn("local function cardViewportSlots(viewW): number\n\treturn partySlotLimit(viewW)\nend", src)
        # 320 -> 1, 1280 -> 3, 1920 -> 3 from the single helper thresholds
        helper = src[src.index("local function partySlotLimit(viewW)"):src.index("local function rebuildCards()")]
        self.assertIn("if w < 700 then", helper)
        self.assertIn("if w < 1280 then", helper)
        self.assertNotIn("w < 1100", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
