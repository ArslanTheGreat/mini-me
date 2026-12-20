"""Pass 72 full model chain and final report roster and proof complete."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_full_model_and_report(self) -> None:
        doc = report_text(self)
        self.assertEqual(len(roster_rows()), 43)
        self.assertIn("29 non-mine", doc.lower())
        self.assertIn("one real proof", doc.lower())
        self.assertIn("fail-first", doc.lower())
        route = model_route_guard(0.0, [-9.0])
        self.assertGreater(route[0], 0.0)
        respawn = model_respawn_cards([{"id": "mica", "slot": 1}], (0.0, 0.0, 0.0), (50.0, 0.0, 0.0))
        self.assertTrue(respawn[0]["at_new"])
        travel = model_travel_cards([{"id": "mica", "slot": 1}, {"id": "ana", "slot": 2}, {"id": "coby", "slot": 3}], "a", "b")
        self.assertEqual([c["slot"] for c in travel], [1, 2, 3])
        opened, slots, ids = model_overlay_roundtrip([{"id": "mica", "slot": 1}], True)
        self.assertEqual((opened, slots, ids), ([False], [1], ["mica"]))
        mirror(self, COMP, MAP_COMP)

if __name__ == "__main__":
    unittest.main(verbosity=2)
