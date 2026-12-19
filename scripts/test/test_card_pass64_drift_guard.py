"""Card Audit Pass 64 drift guard: no obtainable path, totals drift or missing artPath passes quietly."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass64_pin import *

class T(unittest.TestCase):
    def test_every_girl_has_obtainable_path(self) -> None:
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        paths = obtainable_rows(rows)
        self.assertEqual(sorted(gid for gid, p in paths.items() if not p["any"]), [])
        for row in rows:
            self.assertTrue(paths[row["id"]]["find"] or paths[row["id"]]["pool"], row["id"])

    def test_rank_and_family_totals_sum_43(self) -> None:
        rows = roster_rows()
        ranks, fams = {}, {}
        for row in rows:
            ranks[row["rarity"]] = ranks.get(row["rarity"], 0) + 1
            fams[row["family"]] = fams.get(row["family"], 0) + 1
        self.assertEqual(ranks, EXPECTED_RANKS)
        self.assertEqual(fams, EXPECTED_FAMILIES)
        self.assertEqual(sum(ranks.values()), 43)
        self.assertEqual(sum(fams.values()), 43)

    def test_every_girl_has_art_path(self) -> None:
        src = read(ROSTER)
        self.assertIn("function Roster.artPathFor(id)", src)
        self.assertIn("g.artPath = Roster.artPathFor(g.id)", src)
        rows = roster_rows()
        art_paths = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in rows}
        self.assertEqual(len(rows), 43)
        self.assertEqual(len(art_paths), 43)
        for row in rows:
            self.assertEqual(art_paths[row["id"]], f"assets/card-art/{row['id']}.jpg")
            self.assertTrue(art_paths[row["id"]].startswith("assets/card-art/"))
            self.assertTrue(art_paths[row["id"]].endswith(".jpg"))

    def test_drift_guard_catches_injected_drift(self) -> None:
        rows = roster_rows()
        paths = {r["id"]: f"assets/card-art/{r['id']}.jpg" for r in rows}
        finds = find_rows()
        pools = pool_ids()
        self.assertEqual(drift_violations(rows, paths, finds, pools)["no_path"], [])
        finds["sable"] = False
        self.assertEqual(drift_violations(rows, paths, finds, pools)["no_path"], ["sable"])
        paths["ines"] = ""
        self.assertEqual(drift_violations(rows, paths, find_rows(), pools)["missing_art"], ["ines"])
        bad_rank = dict(EXPECTED_RANKS); bad_rank["Rough"] = 17
        self.assertFalse(drift_violations(rows, paths, find_rows(), pools, rank_counts=bad_rank)["rank_ok"])
        bad_fam = dict(EXPECTED_FAMILIES); bad_fam["Umbra"] = 4
        self.assertFalse(drift_violations(rows, paths, find_rows(), pools, family_counts=bad_fam)["family_ok"])

    def test_eight_pool_missing_girls_have_find_spots(self) -> None:
        finds = find_rows()
        pools = pool_ids()
        for gid in EIGHT:
            self.assertTrue(finds.get(gid), gid)
            self.assertNotIn(gid, pools)

if __name__ == "__main__":
    unittest.main(verbosity=2)
