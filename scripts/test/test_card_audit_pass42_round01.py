"""Card audit pass 42 round 01: face DATA clips its children and every data row fits with no overlap."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import ART, read, rect, inside, overlap


class T(unittest.TestCase):
    def test_data_clips_and_rows_stay_inside(self) -> None:
        src = read(ART)
        draw = src[src.index("function CardArt.draw(parent, g, opts)"):src.index("function CardArt.page(parent, g, opts)")]
        self.assertIn("local data = frame(cover, \"Data\", UDim2.fromOffset(CardArt.DATA.x, CardArt.DATA.y),", draw)
        self.assertIn("data.ClipsDescendants = true", draw)
        data = rect(src, "DATA")
        outer = (0.0, 0.0, data[2], data[3])
        rows = {
            "name": (10.0, 3.0, 94.0, 35.0),
            "rarity": (10.0, 36.0, 72.0, 49.0),
            "rank": (98.0, 4.0, 118.0, 24.0),
            "token": (105.0, 26.0, 115.0, 36.0),
            "divider": (10.0, 51.0, 118.0, 52.0),
            "ability": (10.0, 54.0, 118.0, 67.0),
            "stats": (10.0, 69.0, 118.0, 82.0),
        }
        for name, box in rows.items():
            self.assertTrue(inside(box, outer), "%s leaves DATA" % name)
        names = list(rows)
        for i in range(len(names)):
            for j in range(i + 1, len(names)):
                self.assertFalse(overlap(rows[names[i]], rows[names[j]]),
                                 "%s overlaps %s" % (names[i], names[j]))
        self.assertIn('local heroName = line(data, "Hero name", 10, 3, 84, 32,', draw)
        self.assertIn('local heroRarity = line(data, "Hero rarity", 10, 36, 62, 13,', draw)
        self.assertIn('local heroAbility = line(data, "Hero ability", 10, 54, 108, 13,', draw)
        self.assertIn('local heroStats = line(data, "Hero stats", 10, 69, 108, 13,', draw)


if __name__ == "__main__":
    unittest.main(verbosity=2)
