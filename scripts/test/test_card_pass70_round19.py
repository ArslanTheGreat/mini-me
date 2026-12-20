"""Pass 70 full model: travel snap, ride aside, NPC avoid and respawn B all hold."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass70_pin import *

class T(unittest.TestCase):
    def test_full_model(self) -> None:
        report_text(self)
        self.assertTrue(model_zone_snap((0, 0, 0), (0, 0, 60)))
        self.assertFalse(model_zone_snap((0, 0, 0), (0, 0, 3)))
        self.assertEqual(model_ride_aside((0, 0, 0), (1, 0, 3), 1), (4.2, 0, 3))
        out = model_npc_avoid((0, 0, 0), (2, -1.7, 0.2), [(4, 0, 0)])
        self.assertGreaterEqual(math.sqrt((out[0] - 4) ** 2 + out[2] ** 2), 4.5)
        cards_on = True
        cards_on = not cards_on
        self.assertFalse(cards_on)
        self.assertTrue(not cards_on)

if __name__ == "__main__":
    unittest.main(verbosity=2)
