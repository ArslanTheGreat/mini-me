"""Pass 45 round 06: empty or missing face fields show clean fallbacks, never blank rows."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass45_pin import ART, MAP_ART, read, mirror, roster_rows


class T(unittest.TestCase):
    def test_face_safe_fields(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertIn("CardArt.faceSafeField = faceSafeField", src)
        helper = src[src.index("local function faceSafeField(value, fallback)"):src.index("CardArt.faceSafeField = faceSafeField")]
        for token in ("type(value) ~= \"string\"", "string.gsub(value, \"%c+\", \" \")", "string.find(clean, \"%S\") == nil", "return fallback"):
            self.assertIn(token, helper)
        for fn in ("faceAbilityLabel", "faceNameText", "faceRarityLabel"):
            block = src[src.index(f"local function {fn}("):]
            self.assertIn("faceSafeField", block[: block.index("end\n") + 4], fn)
        stat_block = src[src.index("local function faceStatLine("):]
        self.assertIn("tonumber(level)", stat_block[: stat_block.index("CardArt.faceStatLine")])
        for row in roster_rows():
            for key in ("name", "ability", "rarity", "family", "role"):
                self.assertTrue(row.get(key, "").strip(), f"{row.get('id')} missing {key}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
