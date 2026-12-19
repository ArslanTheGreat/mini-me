"""Pass 43 round 01: every face row fits inside the lower DATA half with no overlap."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass43_pin import ART, MAP_ART, read, mirror, face_rows
from card_audit_pass42_pin import rect


class T(unittest.TestCase):
    def test_face_rows_inside_data(self) -> None:
        for path, mapped in ((ART, MAP_ART),):
            src = read(path)
            mirror(self, path, mapped)
            _hx, _hy, dw, dh = rect(src, "DATA")
            rows = face_rows(src)
            names = {row["name"] for row in rows}
            self.assertTrue({"name", "rarity", "rank", "token", "rule", "ability", "stats"} <= names)
            for row in rows:
                x, y, w, h = row["x"], row["y"], row["w"], row["h"]
                self.assertGreaterEqual(x, 0, row["name"])
                self.assertGreaterEqual(y, 0, row["name"])
                self.assertLessEqual(x + w, dw, row["name"])
                self.assertLessEqual(y + h, dh, row["name"])
            for i, a in enumerate(rows):
                for b in rows[i + 1:]:
                    apart = (a["x"] + a["w"] <= b["x"] or b["x"] + b["w"] <= a["x"]
                             or a["y"] + a["h"] <= b["y"] or b["y"] + b["h"] <= a["y"])
                    self.assertTrue(apart, "%s overlaps %s" % (a["name"], b["name"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
