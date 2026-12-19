"""Pass 48 round 11: face name label cuts by UTF-8 character, not bytes, and keeps apostrophes, dashes, accents and double spaces."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, read, mirror, roster_rows, utf8_cut, face_safe


class T(unittest.TestCase):
    def test_face_name_utf8_safe(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.cutFaceChars = cutFaceChars", src)
        cut = src[src.index("local function cutFaceChars(value, limit)"):src.index("CardArt.cutFaceChars = cutFaceChars")]
        self.assertIn("utf8.len(value)", cut)
        self.assertIn("utf8.offset(value, limit + 1)", cut)
        helper = src[src.index("local function faceNameText(value)"):src.index("CardArt.faceNameText = faceNameText")]
        self.assertIn("CardArt.fitFaceText(clean, 20, 84, CardArt.NAME_MIN, Enum.Font.BuilderSansBold)", helper)
        self.assertNotIn("string.sub(clean", helper)
        self.assertNotIn("#clean >", helper)
        sample = "Élodie D'Arc -  Wisp"
        self.assertEqual(face_safe(sample, "?"), sample)
        self.assertEqual(utf8_cut(sample, 20), sample)
        for row in roster_rows():
            self.assertEqual(utf8_cut(row["name"], 20), row["name"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
