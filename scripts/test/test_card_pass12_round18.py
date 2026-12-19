"""Pass 12 round 18: the description page frame gets the card's quiet stone bevel."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass12Round18(unittest.TestCase):
    def test_page_bevel(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal pageBevel = Instance.new("UIGradient")\n'
            '\tpageBevel.Name = "Page bevel"\n'
            '\tpageBevel.Color = ColorSequence.new(Color3.fromRGB(62, 54, 48), Color3.fromRGB(43, 37, 33))\n'
            '\tpageBevel.Rotation = 90\n'
            '\tpageBevel.Parent = page'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('rim.Parent = page'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local inner = frame(page, "Page frame"'))
        self.assertEqual(body.count('"Page bevel"'), 1)
        self.assertEqual(body.count('corner.CornerRadius = UDim.new(0, CardArt.RADIUS)'), 2)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
