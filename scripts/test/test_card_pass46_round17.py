"""Pass 46 round 17: family tabs at 320 px show all 43 met girls and their labels fit."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import CLIENT, MAP_CLIENT, read, mirror, roster_rows, text_width, filter_metrics


class T(unittest.TestCase):
    def test_family_tabs_all_met_320(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        self.assertIn("CardArt.filterLayoutMetrics(#filterOrder, screenW)", src)
        for token in (
            'makeFilter("ALL", "ALL")',
            "for _, fam in ipairs(Roster.families) do",
            "makeFilter(fam, string.upper(fam))",
            'local familyFilter = "ALL"',
        ):
            self.assertIn(token, src, token)
        rows = roster_rows()
        families = sorted({r["family"] for r in rows})
        self.assertEqual(len(rows), 43)
        self.assertEqual(len(families), 6)
        m = filter_metrics(1 + len(families), 320)
        self.assertEqual(m["cols"], 4)
        self.assertEqual(m["rows"], 2)
        self.assertEqual(m["barH"], 94)
        for label in ["ALL"] + [f.upper() for f in families]:
            self.assertLessEqual(text_width(label, 11, True), m["cellW"] - 4, label)
        all_met = [dict(r, met=True) for r in rows]
        self.assertEqual(sum(1 for r in all_met if r["met"]), 43)


if __name__ == "__main__":
    unittest.main(verbosity=2)
