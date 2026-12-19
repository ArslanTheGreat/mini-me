"""Pass 13 round 12: each party edge card gets the binder mount sleeve behind it."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass13Round12(unittest.TestCase):
    def test_edge_mount(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        draw = body.split("local function drawEdge()", 1)[1].split("-- ---------------------------------------------------------------- the collection page", 1)[0]
        clean = (
            '\t\tlocal edgeMount = Instance.new("Frame")\n'
            '\t\tedgeMount.Name = "Edge mount"\n'
            '\t\tedgeMount.Position = UDim2.fromOffset(-2, -2)\n'
            '\t\tedgeMount.Size = UDim2.fromOffset(CardArt.W + 4, CardArt.H + 4)\n'
            '\t\tedgeMount.BackgroundColor3 = Color3.fromRGB(26, 22, 20)\n'
            '\t\tedgeMount.BackgroundTransparency = 0.08\n'
            '\t\tedgeMount.BorderSizePixel = 0\n'
            '\t\tedgeMount.ZIndex = 0\n'
            '\t\tedgeMount.Parent = slot\n'
            '\t\tlocal edgeMountCorner = Instance.new("UICorner")\n'
            '\t\tedgeMountCorner.CornerRadius = UDim.new(0, 10)\n'
            '\t\tedgeMountCorner.Parent = edgeMount\n'
            '\t\tlocal edgeMountEdge = Instance.new("UIStroke")\n'
            '\t\tedgeMountEdge.Name = "Edge mount edge"\n'
            '\t\tedgeMountEdge.Color = Color3.fromRGB(110, 103, 92)\n'
            '\t\tedgeMountEdge.Thickness = 1\n'
            '\t\tedgeMountEdge.Transparency = 0.35\n'
            '\t\tedgeMountEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border\n'
            '\t\tedgeMountEdge.Parent = edgeMount'
        )
        self.assertIn(clean, draw)
        self.assertLess(draw.index("slot.Parent = edge"), draw.index(clean))
        self.assertLess(draw.index(clean), draw.index('\t\tlocal inner = Instance.new("Frame")'))
        self.assertEqual(body.count('"Edge mount"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
