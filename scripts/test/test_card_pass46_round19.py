"""Pass 46 round 19: tier and family tab selection stays readable and survives close/reopen."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import CLIENT, MAP_CLIENT, read, mirror, roster_rows, text_width, filter_metrics


class T(unittest.TestCase):
    def test_tier_family_selection(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        tier_fn = src[src.index("local function makeTier(name, label)"):src.index('makeTier("ALL", "ALL")')]
        for token in ("tierFilter = name", "tierButtons", "Tier mark", "drawPageNow()"):
            self.assertIn(token, tier_fn, token)
        page = src[src.index("function drawPageNow()"):src.index("-- ---------------------------------------------------------------- the reveal cinematic")]
        self.assertIn('tierFilter == "ALL" or g.rarity == tierFilter', page)
        close_page = src[src.index("closePage = function()"):src.index("local function openPage()")]
        self.assertNotIn("familyFilter =", close_page)
        self.assertNotIn("tierFilter =", close_page)
        rows = roster_rows()
        labels = ["ALL"] + [t.upper() for t in ("Prism", "Radiant", "Lustrous", "Polished", "Rough")]
        for w in (320, 360, 430):
            m = filter_metrics(len(labels), w)
            for label in labels:
                self.assertLessEqual(text_width(label, 11, True), m["cellW"] - 4, (w, label))
        for fam in sorted({r["family"] for r in rows}):
            self.assertGreater(sum(1 for r in rows if r["family"] == fam), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
