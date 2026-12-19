"""Pass 13 round 17: each party edge mount gets a quiet bottom base line."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass13Round17(unittest.TestCase):
    def test_edge_mount_base(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        clean = (
            '\t\tlocal edgeMountBase = Instance.new("Frame")\n'
            '\t\tedgeMountBase.Name = "Edge mount base"\n'
            '\t\tedgeMountBase.Position = UDim2.new(0, 2, 1, -2)\n'
            '\t\tedgeMountBase.Size = UDim2.new(1, -4, 0, 1)\n'
            '\t\tedgeMountBase.BackgroundColor3 = Color3.fromRGB(23, 19, 16)\n'
            '\t\tedgeMountBase.BackgroundTransparency = 0.55\n'
            '\t\tedgeMountBase.BorderSizePixel = 0\n'
            '\t\tedgeMountBase.ZIndex = 1\n'
            '\t\tedgeMountBase.Parent = edgeMount'
        )
        self.assertIn(clean, draw)
        self.assertLess(draw.index("edgeMountTop.Parent = edgeMount"), draw.index(clean))
        self.assertLess(draw.index(clean), draw.index('\t\tlocal inner = Instance.new("Frame")'))
        self.assertEqual(body.count('"Edge mount base"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
