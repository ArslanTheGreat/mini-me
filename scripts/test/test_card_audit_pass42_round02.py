"""Card audit pass 42 round 02: hero name fit helper and truncate fallback for impossible names."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import ART, read


class T(unittest.TestCase):
    def test_hero_name_fits_helper_and_fallback(self) -> None:
        src = read(ART)
        self.assertIn("local heroNameFits = nil", src)
        self.assertIn("heroNameFits = function(name: string): boolean", src)
        block = src[src.index("heroNameFits = function(name: string): boolean"):src.index("CardArt.heroNameFits = heroNameFits")]
        for token in (
            'if type(name) ~= "string" then',
            "local ok, fits = pcall(function()",
            "TextService:GetTextSize(safe, CardArt.NAME_MIN, Enum.Font.BuilderSansBold,",
            "Vector2.new(CardArt.HERO_NAME.w, 1000))",
            "bounds.X > CardArt.HERO_NAME.w + 0.5 or bounds.Y > CardArt.HERO_NAME.h + 0.5",
            "return ok and fits == true",
        ):
            self.assertIn(token, block, token)
        self.assertIn("CardArt.heroNameFits = heroNameFits", src)
        draw = src[src.index("function CardArt.draw(parent, g, opts)"):src.index("function CardArt.page(parent, g, opts)")]
        self.assertIn("heroName.TextTruncate = Enum.TextTruncate.None", draw)
        self.assertIn("if not CardArt.heroNameFits(displayName) then\n\t\theroName.TextTruncate = Enum.TextTruncate.AtEnd\n\tend", draw)
        self.assertLess(draw.index("heroName.TextWrapped = true"), draw.index("if not CardArt.heroNameFits(displayName) then"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
