"""Pass 11 round 8: the flipped detail card gets a binder sleeve behind it."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass11Round08(unittest.TestCase):
    def test_detail_mount_sleeve(self) -> None:
        body = src(CLIENT)
        clean = (
            'detailMount = Instance.new("Frame")\n'
            'detailMount.Name = "Detail mount"\n'
            'detailMount.BackgroundColor3 = Color3.fromRGB(26, 22, 20)\n'
            'detailMount.BackgroundTransparency = 0.08\n'
            'detailMount.BorderSizePixel = 0\n'
            'detailMount.ZIndex = 37\n'
            'detailMount.Parent = detailContent\n'
            'local detailMountCorner = Instance.new("UICorner")\n'
            'detailMountCorner.CornerRadius = UDim.new(0, 10)\n'
            'detailMountCorner.Parent = detailMount\n'
            'local detailMountEdge = Instance.new("UIStroke")\n'
            'detailMountEdge.Name = "Detail mount edge"\n'
            'detailMountEdge.Color = Color3.fromRGB(110, 103, 92)\n'
            'detailMountEdge.Thickness = 1\n'
            'detailMountEdge.Transparency = 0.35\n'
            'detailMountEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border\n'
            'detailMountEdge.Parent = detailMount'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('detailContent.Parent = detailScroll'), body.index(clean))
        self.assertLess(body.index(clean), body.index('detailCard = Instance.new("Frame")'))
        self.assertEqual(body.count('"Detail mount"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
