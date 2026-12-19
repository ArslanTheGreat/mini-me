"""Pass 61 round 10: every rank label fits its thumb cell and the rank count is five plus ALL."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass61_pin import *

class T(unittest.TestCase):
    def test_rank_labels_fit_and_count(self) -> None:
        src = read(CLIENT)
        mirror(self, CLIENT, MAP_CLIENT)
        block = layout_src(src)
        self.assertIn("if tierCellW < FILTER_LABEL_MIN_W then", block)
        rows = roster_rows()
        tiers = sorted({r["rarity"] for r in rows})
        self.assertEqual(tiers, ["Lustrous", "Polished", "Prism", "Radiant", "Rough"])
        counts = {t: sum(1 for r in rows if r["rarity"] == t) for t in tiers}
        labels = ["ALL"] + [f"{t.upper()} {counts[t]}" for t in ["Prism", "Radiant", "Lustrous", "Polished", "Rough"]]
        for w in (280, 320, 360, 430):
            m = filter_metrics(len(labels), w)
            for label in labels:
                self.assertLessEqual(text_width(label, 11, True), m["cellW"] - 6, (w, label))

if __name__ == "__main__":
    unittest.main(verbosity=2)
