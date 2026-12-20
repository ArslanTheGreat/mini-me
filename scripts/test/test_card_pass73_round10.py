"""B hides all party cards without rebuild or losing slots"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_hide_with_b(self) -> None:
        doc_text(self)
        e2e_text(self)
        comp = read(COMP)
        key = between(comp, 'if input.KeyCode == Enum.KeyCode.B then', '\t\tapplyCardVisibility()')
        for token in ("cardsOn = not cardsOn", "local show = cardsOn and not overlayOpen()", "c.gui.Enabled = show", "table.clear(smoothed)"):
            self.assertIn(token, key, token)
        self.assertNotIn("rebuildCards", key)
        self.assertNotIn(":Destroy()", key)
        self.assertNotIn("table.clear(cards)", key)
        r = e2e_run()
        self.assertIn("STEP 7 OK hide_with_b", r.stdout)
        self.assertIn("cards hidden", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
