"""Pass 52 round 01: all 43 roster girls carry a real map zone and the locked detail uses that hint."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass52_pin import ART, MAP_ART, read, mirror, beta_zones, map_zones, roster_rows, detail_sentence_ok


class T(unittest.TestCase):
    def test_roster_zone_hints_exist_on_map(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        zones = beta_zones()
        mz = map_zones()
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        for r in rows:
            self.assertIn(r["zone"], zones, r["id"])
            self.assertIn(r["zone"], mz, r["id"])
            self.assertEqual(zones[r["zone"]], mz[r["zone"]], r["id"])
        self.assertTrue(detail_sentence_ok(art), "locked detail must use the same zone hint")


if __name__ == "__main__":
    unittest.main(verbosity=2)
