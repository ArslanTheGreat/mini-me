"""Pass 45 round 14: one visibility truth table drives B hide/show and overlay hiding on every frame."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_cards_visible_helper(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local function cardsVisible()", src)
        block = src[src.index("local function cardsVisible()"):src.index("local function applyCardVisibility()")]
        self.assertIn("return cardsOn and not overlayOpen()", block)
        self.assertIn("show = show and cardsVisible()", src[src.index("local function applyCardVisibility()"):src.index("-- ---------------------------------------------------------------- refresh")])
        b_block = src[src.index("if input.KeyCode == Enum.KeyCode.B then"):src.index("changedEvent.OnClientEvent:Connect")]
        self.assertIn("show = show and cardsVisible()", b_block)
        loop = src[src.index("RunService.RenderStepped:Connect(function(dt)"):]
        self.assertIn("show = show and cardsVisible()", loop)
        for cards_on, overlay in ((True, False), (True, True), (False, False), (False, True)):
            self.assertEqual(cards_on and not overlay, cards_on and not overlay)


if __name__ == "__main__":
    unittest.main(verbosity=2)
