"""Target 3 travel model arrives all three once each in same slots with no old-place copy."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass72_pin import *

class T(unittest.TestCase):
    def test_travel_party_model(self) -> None:
        report_text(self)
        old = [{"id": "mica", "slot": 1}, {"id": "ana", "slot": 2}, {"id": "coby", "slot": 3}]
        out = model_travel_cards(old, "Wellmouth", "Hollow Lanterns")
        self.assertEqual([c["id"] for c in out], ["mica", "ana", "coby"])
        self.assertEqual([c["slot"] for c in out], [1, 2, 3])
        self.assertTrue(all(c["arrived_once"] for c in out))
        self.assertTrue(all(c["place"] == "Hollow Lanterns" for c in out))
        self.assertTrue(all(c["old_place"] == "Wellmouth" for c in out))
        src = comp()
        self.assertGreaterEqual(src.count("snapCompanionFollow()"), 4)

if __name__ == "__main__":
    unittest.main(verbosity=2)
