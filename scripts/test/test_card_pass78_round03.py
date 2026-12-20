"""Pass 78 round 3: existing rows show real current ids and the new-id column starts blank."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_current_ids_and_blank_column(self) -> None:
        ids = parse_ids(BETA_IDS)
        rows = sheet_rows()
        for r in rows:
            if r["girl"] in ids:
                self.assertEqual(r["current"], ids[r["girl"]], r["girl"])
            else:
                self.assertEqual(r["current"], "none", r["girl"])
            self.assertEqual(r["new"], "", f"{r['girl']} blank Roblox id column must start empty")
        self.assertEqual(parse_ids(BETA_IDS), parse_ids(MAP_IDS), "both CardArtIds copies must match")
        self.assertEqual(len(ids), 22)

if __name__ == "__main__":
    unittest.main(verbosity=2)
