"""Pass 13 round 16: each party edge mount gets a quiet top highlight line."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass13Round16(unittest.TestCase):
    def test_edge_mount_top(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        clean = (
            '\t\tlocal edgeMountTop = Instance.new("Frame")\n'
            '\t\tedgeMountTop.Name = "Edge mount top"\n'
            '\t\tedgeMountTop.Position = UDim2.fromOffset(2, 1)\n'
            '\t\tedgeMountTop.Size = UDim2.new(1, -4, 0, 1)\n'
            '\t\tedgeMountTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n'
            '\t\tedgeMountTop.BackgroundTransparency = 0.65\n'
            '\t\tedgeMountTop.BorderSizePixel = 0\n'
            '\t\tedgeMountTop.ZIndex = 1\n'
            '\t\tedgeMountTop.Parent = edgeMount'
        )
        self.assertIn(clean, draw)
        self.assertLess(draw.index("edgeMountEdge.Parent = edgeMount"), draw.index(clean))
        self.assertLess(draw.index(clean), draw.index('\t\tlocal inner = Instance.new("Frame")'))
        self.assertEqual(body.count('"Edge mount top"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
