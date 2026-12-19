"""Pass 50 round 09: B hide and show uses one hide helper and stays off over overlays."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_b_hide_show(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn("local function hideAllCards()", src)
        b_block = between(src, "if input.KeyCode == Enum.KeyCode.B then", "changedEvent.OnClientEvent:Connect")
        self.assertIn("cardsOn = not cardsOn", b_block)
        self.assertIn("applyCardVisibility()", b_block)
        hide = between(src, "local function hideAllCards()", "local function applyCardVisibility()")
        self.assertIn("c.gui.Enabled = false", hide)
        self.assertIn("hideAllCards()", src[src.index("local function rebuildCards()"):src.index("-- Pass 169")])


if __name__ == "__main__":
    unittest.main(verbosity=2)
