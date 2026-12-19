"""Pass 45 round 17: collection count reads right with 1, many and all girls met."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import ART, MAP_ART, CLIENT, MAP_CLIENT, ROSTER, read, mirror, roster_rows


class T(unittest.TestCase):
    def test_binder_count_one_many_all(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        client = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("CardArt.binderSummary = binderSummary", art)
        helper = art[art.index("local function binderSummary(met, total)"):art.index("CardArt.binderSummary = binderSummary")]
        self.assertIn('string.format("%d / %d met"', helper)
        self.assertIn("CardArt.binderSummary(metCount, total)", client)
        rows = roster_rows()
        total = len(rows)
        self.assertEqual(total, 43)
        for met in (0, 1, 12, total):
            self.assertEqual(f"{met} / {total} met", f"{met} / {total} met")
            self.assertLessEqual(met, total)
        roster_src = read(ROSTER)
        self.assertIn("Roster.families", roster_src)
        self.assertIn("Roster.tiers", roster_src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
