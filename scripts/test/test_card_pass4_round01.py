"""Pass 4 round 1: a quiet static stone bevel gradient on the card frame gives the face depth."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass4Round01(unittest.TestCase):
    def test_frame_bevel_gradient(self) -> None:
        body = src()
        self.assertIn('\tlocal frameGrad = Instance.new("UIGradient")', body)
        self.assertIn('\tframeGrad.Name = "Frame bevel"', body)
        self.assertIn('\tframeGrad.Color = ColorSequence.new(Color3.fromRGB(62, 54, 48), Color3.fromRGB(43, 37, 33))', body)
        self.assertIn("\tframeGrad.Rotation = 90", body)
        self.assertIn("\tframeGrad.Parent = root", body)
        self.assertIn("\tcorner.Parent = root", body)
        self.assertLess(body.index("corner.Parent = root"), body.index("frameGrad.Parent = root"))
        self.assertLess(body.index("frameGrad.Parent = root"), body.index('rim.Name = "Rim"'))
        self.assertIn("root.BackgroundColor3 = FRAME", body)
        self.assertEqual(body.count('"Frame bevel"'), 1)
        self.assertNotIn("TweenService", body)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
