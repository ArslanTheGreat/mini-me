"""Pass 48 round 12: face ability label cuts by UTF-8 character and keeps the full short ability name."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import ART, MAP_ART, read, mirror, roster_rows, utf8_cut, face_safe


class T(unittest.TestCase):
    def test_face_ability_utf8_safe(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        helper = src[src.index("local function faceAbilityLabel(value)"):src.index("CardArt.faceAbilityLabel = faceAbilityLabel")]
        self.assertIn("cutFaceChars(head, 18)", helper)
        self.assertIn("cutFaceChars(clean, 18)", helper)
        self.assertNotIn("string.sub(head", helper)
        self.assertNotIn("#head >", helper)
        self.assertNotIn("#clean >", helper)
        sample = "Dawn-Quill: l'éclat de l'aube"
        self.assertEqual(face_safe(sample.split(":")[0], "Ability"), "Dawn-Quill")
        self.assertEqual(utf8_cut("Éclat d'Aurore -  Lune", 18), "Éclat d'Aurore -  ")
        for row in roster_rows():
            head = row["ability"].split(":", 1)[0]
            self.assertEqual(utf8_cut(head, 18), head, row["id"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
