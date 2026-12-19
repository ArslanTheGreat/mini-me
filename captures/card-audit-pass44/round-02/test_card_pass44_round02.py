"""Pass 44 round 02: zero-size, missing-name and duplicate face rows fail the fit guard."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import ART, MAP_ART, read, mirror
from card_audit_pass42_pin import num


class T(unittest.TestCase):
    def test_row_min_and_names(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertEqual(num(src, "FACE_ROW_MIN"), 1.0)
        rows = src[src.index("function CardArt.faceRowsFit()"):src.index("function CardArt.faceBottomSlack()")]
        for token in (
            "local seen = {}",
            'if type(row.name) ~= "string" or row.name == "" or seen[row.name] then\n\t\t\treturn false\n\t\tend',
            "seen[row.name] = true",
            "if w < CardArt.FACE_ROW_MIN or h < CardArt.FACE_ROW_MIN then\n\t\t\treturn false\n\t\tend",
        ):
            self.assertIn(token, rows, token)
        self.assertLess(rows.index("seen[row.name] = true"), rows.index("if w < CardArt.FACE_ROW_MIN"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
