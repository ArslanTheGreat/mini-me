"""Pass 6 round 3: the tap page shows the rank letter in a bordered badge beside the ability pill."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass6Round03(unittest.TestCase):
    def test_page_rank_badge(self) -> None:
        body = src()
        block = body[body.index("function CardArt.page(parent, g, opts)"):]
        clean = (
            '\tlocal pageRank = frame(page, "Page rank badge", UDim2.fromScale(0.72, 0.21), UDim2.fromScale(0.21, 0.09), RARITY_BAR_INK)\n'
            '\tpageRank.ZIndex = 4\n'
            '\tlocal pageRankCorner = Instance.new("UICorner")\n'
            '\tpageRankCorner.CornerRadius = UDim.new(0, 4)\n'
            '\tpageRankCorner.Parent = pageRank\n'
            '\tlocal pageRankEdge = Instance.new("UIStroke")\n'
            '\tpageRankEdge.Name = "Page rank edge"\n'
            '\tpageRankEdge.Color = rank.colour\n'
            '\tpageRankEdge.Thickness = 1\n'
            '\tpageRankEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border\n'
            '\tpageRankEdge.Parent = pageRank\n'
            '\tlocal pageRankText = text(pageRank, "Rank letter", { x = 0.05, y = 0.05, w = 0.9, h = 0.9 }, Enum.Font.BuilderSansExtraBold, rank.colour, rank.rank)\n'
            '\tpageRankText.TextXAlignment = Enum.TextXAlignment.Center\n'
            '\tpageRankText.TextStrokeColor3 = RARITY_BAR_INK\n'
            '\tpageRankText.TextStrokeTransparency = 0.55\n'
            '\tpageRankText.ZIndex = 5'
        )
        self.assertIn(clean, block)
        self.assertLess(block.index("pillText.ZIndex = 5"), block.index("local pageRank ="))
        self.assertLess(block.index("pageRankText.ZIndex = 5"), block.index('local sentenceBox = frame(page, "Description box"'))
        self.assertEqual(body.count('"Page rank badge"'), 1)
        self.assertEqual(body.count("TextScaled = true"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
