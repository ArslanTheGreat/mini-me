"""Target 3 the eight pool-missing girls are obtainable today by world find spot."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

ROSTER_ART_PATHS = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in roster_rows()}

class T(unittest.TestCase):
    def test_eight_obtainable_find_spot(self) -> None:
        doc = report_text(self)
        server = read(SERVER)
        rows = {r["id"]: r for r in roster_rows()}
        self.assertEqual(len(rows), 43)
        finds = find_rows()
        pools = pool_ids()
        for gid in EIGHT:
            self.assertIn(gid, rows)
            self.assertTrue(finds[gid], gid)
            self.assertNotIn(gid, pools)
        self.assertIn("for _, g in ipairs(Roster.placed()) do", server)
        self.assertIn("local pos = Roster.spot(g)", server)
        self.assertIn("if pos then", server)
        self.assertIn("makeFind(g, pos)", server)
        self.assertIn("Roster.hasFindPath(g)", read(ROSTER))
        for gid in EIGHT:
            self.assertIn(f"`{gid}`", doc)
        self.assertIn("obtainable today", doc.lower())
        self.assertIn("No Gemkin data change is needed", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
