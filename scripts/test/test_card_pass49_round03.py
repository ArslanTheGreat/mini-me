"""Pass 49 round 03: face rarity, ability and stat rows are rebalanced inside DATA for 14 px text."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size, rect, face_rows


class T(unittest.TestCase):
    def test_face_rows_rebalanced(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        size = line_size(src)
        data = rect(src, "DATA")
        rows = face_rows(src)
        self.assertEqual(set(rows), {"name", "rarity", "rank", "token", "rule", "ability", "stats"})
        for name, (x, y, w, h) in rows.items():
            self.assertGreaterEqual(x, 0)
            self.assertGreaterEqual(y, 0)
            self.assertLessEqual(x + w, data[2], name)
            self.assertLessEqual(y + h, data[3], name)
        names = list(rows)
        for i, a in enumerate(names):
            ax, ay, aw, ah = rows[a]
            for b in names[i + 1 :]:
                bx, by, bw, bh = rows[b]
                apart = ax + aw <= bx or bx + bw <= ax or ay + ah <= by or by + bh <= ay
                self.assertTrue(apart, (a, b))
        for name in ("rarity", "ability", "stats"):
            self.assertGreaterEqual(rows[name][3], size + 1, name)
        self.assertLessEqual(rows["stats"][1] + rows["stats"][3], data[3] - 2)
        draw = src[src.index("function CardArt.draw("):src.index("function CardArt.page(")]
        self.assertIn('line(data, "Hero rarity", 10, 35, 84, 15,', draw)
        self.assertIn('line(data, "Hero ability", 10, 52, 108, 15,', draw)
        self.assertIn('line(data, "Hero stats", 10, 67, 108, 15,', draw)


if __name__ == "__main__":
    unittest.main(verbosity=2)
