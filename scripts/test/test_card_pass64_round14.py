"""Target 3 exact zones for the eight girls and Gemkin data left untouched."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_eight_zones_and_gemkin_untouched(self) -> None:
        doc = report_text(self)
        rows = {r["id"]: r for r in roster_rows()}
        zones = zones_built()
        stops = tree_stop_rows()
        expected = {gid: rows[gid]["zone"] for gid in EIGHT}
        self.assertEqual(expected, {"brannoc": "tree", "corin": "cave", "ines": "deep", "odile": "deep",
                                    "orla": "tree", "rook": "cave", "sable": "deep", "tamsin": "deep"})
        for gid, zone in expected.items():
            self.assertTrue(zones[zone], gid)
            if zone == "tree":
                self.assertIn(gid, stops)
        for gid, zone in expected.items():
            self.assertIn(f"`{gid}`", doc)
            self.assertIn(zone, doc)
        self.assertIn("Gemkin data untouched", doc)
        self.assertIn("GemkinPools", doc)
        self.assertIn("GemkinMining", doc)
        self.assertIn("reported to owner", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
