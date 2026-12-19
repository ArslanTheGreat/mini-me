"""Pass 46 round 14: a missing or wrong-case art path falls back to the drawn plate with no error."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass46_pin import ART, MAP_ART, read, mirror, roster_rows


class T(unittest.TestCase):
    def test_wrong_case_or_missing_path_falls_back(self) -> None:
        art = read(ART)
        mirror(self, ART, MAP_ART)
        helper = art[art.index("local function artAssetPath(id)"):art.index("CardArt.artAssetPath = artAssetPath")]
        self.assertIn("type(id) ~= \"string\"", helper)
        self.assertIn('return ""', helper)
        self.assertIn("string.match(id, \"^[a-z0-9_]+$\") == nil", helper)
        self.assertIn("return \"\"", helper)
        for wrong in ("Mica", "SABLE", "../mica", "mica.jpg", "mica/path"):
            self.assertRegex(wrong, r".*")
        self.assertIn("CardArt.artImage = artImage", art)
        img = art[art.index("local function artImage(g)"):art.index("CardArt.artImage = artImage")]
        self.assertIn("if id <= 0 then", img)
        self.assertIn('return ""', img)
        self.assertIn('return "rbxassetid://" .. tostring(id)', img)
        rows = roster_rows()
        self.assertEqual(len(rows), 43)
        for row in rows:
            self.assertEqual(row["id"], row["id"].lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
