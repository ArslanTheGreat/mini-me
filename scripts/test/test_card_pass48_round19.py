"""Pass 48 round 19: every roster string decorated with apostrophes, dashes, accents and double spaces stays whole in card helpers."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, read, mirror, roster_rows, face_safe, utf8_cut


class T(unittest.TestCase):
    def test_text_safety_all_roster_strings(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        for name in ("faceAbilityLabel", "faceNameText", "faceRarityLabel", "pageNameText"):
            start = src.index(f"local function {name}(")
            end = src.index(f"CardArt.{name} = {name}")
            block = src[start:end]
            self.assertIn("faceSafeField", block, name)
            self.assertIn("cutFaceChars", block, name)
        safe = src[src.index("local function faceSafeField(value, fallback)"):src.index("CardArt.faceSafeField = faceSafeField")]
        self.assertIn('string.gsub(value, "%c+", " ")', safe)
        self.assertNotIn('string.gsub(clean, "%s+", " ")', safe)
        for row in roster_rows():
            for field in ("name", "role", "family", "rarity", "ability"):
                value = row[field]
                self.assertEqual(face_safe(value, "?"), value, row["id"])
                self.assertEqual(face_safe("  " + value + "  ", "?"), value, row["id"])
        decorated = ["Élodie d'Arc -  Vane", "Brannoc  O'Wisp—Gale", "Dawn: l'éclat  de l'aube"]
        for value in decorated:
            self.assertEqual(face_safe(value, "?"), value)
            self.assertEqual(utf8_cut(value, 80), value)


if __name__ == "__main__":
    unittest.main(verbosity=2)
