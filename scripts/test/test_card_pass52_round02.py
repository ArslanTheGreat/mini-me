"""Pass 52 round 02: the six map zone names match exactly, with no typo or blank hint."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import ART, MAP_ART, read, mirror, beta_zones, map_zones, zone_hints, detail_sentence_ok


class T(unittest.TestCase):
    def test_zone_names_match_map_exactly(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        zones, mz = beta_zones(), map_zones()
        expected = {
            "street": "Wellmouth street", "plaza": "Wellmouth plaza",
            "cutting": "Cutting House bench", "cave": "mine mouth",
            "deep": "bottom of the mine", "tree": "Great Tree route",
        }
        self.assertEqual(zones, expected)
        for key, name in zones.items():
            self.assertIn(key, mz, key)
            self.assertEqual(mz[key], name, key)
        for hint in zone_hints().values():
            self.assertTrue(hint.strip())
            self.assertNotIn("\n", hint)
            self.assertNotIn("\t", hint)
        self.assertTrue(detail_sentence_ok(art), "locked detail must use the same zone hint")


if __name__ == "__main__":
    unittest.main(verbosity=2)
