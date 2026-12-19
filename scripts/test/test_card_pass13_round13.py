"""Pass 13 round 13: the big reveal card gets a binder mount sleeve behind it that grows with the card."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass13Round13(unittest.TestCase):
    def test_reveal_mount(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        clean = (
            'local cinemaMount = Instance.new("Frame")\n'
            'cinemaMount.Name = "Reveal mount"\n'
            'cinemaMount.AnchorPoint = Vector2.new(0.5, 0.5)\n'
            'cinemaMount.Position = UDim2.fromScale(0.5, 0.46)\n'
            'cinemaMount.Size = UDim2.new(0, CINEMA_FULL_W + 16, 0, (CINEMA_FULL_W + 16) * CardArt.H / CardArt.W)\n'
            'cinemaMount.BackgroundColor3 = Color3.fromRGB(26, 22, 20)\n'
            'cinemaMount.BackgroundTransparency = 0.12\n'
            'cinemaMount.BorderSizePixel = 0\n'
            'cinemaMount.ZIndex = 40\n'
            'cinemaMount.Parent = cinema\n'
            'local cinemaMountCorner = Instance.new("UICorner")\n'
            'cinemaMountCorner.CornerRadius = UDim.new(0, 12)\n'
            'cinemaMountCorner.Parent = cinemaMount\n'
            'local cinemaMountEdge = Instance.new("UIStroke")\n'
            'cinemaMountEdge.Name = "Reveal mount edge"\n'
            'cinemaMountEdge.Color = Color3.fromRGB(110, 103, 92)\n'
            'cinemaMountEdge.Thickness = 1\n'
            'cinemaMountEdge.Transparency = 0.25\n'
            'cinemaMountEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border\n'
            'cinemaMountEdge.Parent = cinemaMount'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index("cinema.Parent = gui"), body.index(clean))
        self.assertLess(body.index(clean), body.index('local cinemaCard = Instance.new("Frame")'))
        self.assertIn("cinemaMount.Size = UDim2.new(0, CINEMA_START_W + 16, 0, (CINEMA_START_W + 16) * CardArt.H / CardArt.W)", body)
        self.assertIn("cinemaMount.Size = UDim2.new(0, growWidth + 16, 0, (growWidth + 16) * CardArt.H / CardArt.W)", body)
        self.assertEqual(body.count('"Reveal mount"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
