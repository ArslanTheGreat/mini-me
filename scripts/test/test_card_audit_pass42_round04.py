"""Card audit pass 42 round 04: face rarity, ability and stats lines shrink to fit 108 px at any text length."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import ART, read


class T(unittest.TestCase):
    def test_fit_line_size_helper_and_face_use(self) -> None:
        src = read(ART)
        self.assertIn("local function fitLineSize(value, width, sizes, font)", src)
        block = src[src.index("local function fitLineSize(value, width, sizes, font)"):src.index("CardArt.fitLineSize = fitLineSize")]
        for token in (
            'if type(sizes) ~= "table" or #sizes == 0 then',
            "local widestAllowed = tonumber(width) or 0",
            "if widestAllowed ~= widestAllowed or widestAllowed < 1 or widestAllowed == math.huge then",
            "local ok, picked = pcall(function()",
            "TextService:GetTextSize(safe, candidate, font, Vector2.new(1000, 1000))",
            "if bounds.X <= widestAllowed + 0.5 then",
            "return sizes[#sizes]",
        ):
            self.assertIn(token, block, token)
        self.assertIn("CardArt.fitLineSize = fitLineSize", src)
        draw = src[src.index("function CardArt.draw(parent, g, opts)"):src.index("function CardArt.page(parent, g, opts)")]
        for token in (
            "heroRarity.TextSize = CardArt.fitLineSize(word, 62, { CardArt.LINE_SIZE, 11, 10 }, Enum.Font.BuilderSans)",
            "heroAbility.TextSize = CardArt.fitLineSize(attackName, 108, { CardArt.LINE_SIZE, 11, 10 }, Enum.Font.BuilderSansBold)",
            "heroStats.TextSize = CardArt.fitLineSize(playerStat, 108, { CardArt.LINE_SIZE, 11, 10 }, Enum.Font.BuilderSansExtraBold)",
            "t.TextTruncate = Enum.TextTruncate.AtEnd",
        ):
            self.assertIn(token, src if token.startswith("t.TextTruncate") else draw, token)
        self.assertLess(draw.index('local heroAbility = line(data, "Hero ability"'), draw.index("heroAbility.TextSize = CardArt.fitLineSize"))
        self.assertLess(draw.index('local heroStats = line(data, "Hero stats"'), draw.index("heroStats.TextSize = CardArt.fitLineSize"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
