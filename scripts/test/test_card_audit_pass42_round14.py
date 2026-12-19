"""Card audit pass 42 round 14: a freshly built floating card starts disabled until the show rule runs."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import COMP, read


class T(unittest.TestCase):
    def test_spawn_card_starts_disabled_then_show_rule(self) -> None:
        src = read(COMP)
        make = src[src.index("local function makeCard(slot, girl)"):src.index("-- PASS 201:")]
        self.assertIn("gui.Enabled = false", make)
        self.assertLess(make.index("gui.Parent = part"), make.index("gui.Enabled = false"))
        self.assertLess(make.index("gui.Enabled = false"), make.index("return { part = part"))
        self.assertGreaterEqual(src.count("local show = cardsOn and not overlayOpen()"), 3)
        self.assertIn("local cardsOn = true", src)
        self.assertIn("if input.KeyCode == Enum.KeyCode.B then", src)
        self.assertIn("cardsOn = not cardsOn", src)
        redraw = src[src.index("local function redraw()"):src.index("local function refresh()")]
        self.assertIn("local show = cardsOn and not overlayOpen()", redraw)
        self.assertIn("c.gui.Enabled = show", redraw)


if __name__ == "__main__":
    unittest.main(verbosity=2)
