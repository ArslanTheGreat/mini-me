"""Target 2 respawn model puts every card at the new spot once and keeps no death-spot position."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_respawn_cross_zone_model(self) -> None:
        report_text(self)
        old = [{"id": "mica", "slot": 1}, {"id": "ana", "slot": 2}, {"id": "coby", "slot": 3}]
        out = model_respawn_cards(old, (100.0, 20.0, -50.0), (-200.0, 5.0, 80.0))
        self.assertEqual([c["id"] for c in out], ["mica", "ana", "coby"])
        self.assertEqual([c["slot"] for c in out], [1, 2, 3])
        self.assertTrue(all(c["at_new"] for c in out))
        self.assertTrue(all(c["root"] != c["old_root"] for c in out))
        src = comp()
        self.assertIn("table.clear(smoothed)", src[src.index("player.CharacterAdded:Connect(function()"):src.index("player.CharacterRemoving:Connect(function()")])

if __name__ == "__main__":
    unittest.main(verbosity=2)
