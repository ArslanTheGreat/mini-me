"""Pass 3 round 12: tap page title bar gets a static neutral bevel gradient matching the card face."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass3Round12(unittest.TestCase):
    def test_page_title_bevel(self) -> None:
        body = src()
        self.assertIn('local pageTitleGrad = Instance.new("UIGradient")', body)
        self.assertIn('pageTitleGrad.Name = "Page title bevel"', body)
        self.assertIn("pageTitleGrad.Color = ColorSequence.new(Color3.fromRGB(58, 50, 44), Color3.fromRGB(38, 33, 29))", body)
        self.assertIn("pageTitleGrad.Rotation = 90", body)
        self.assertIn("pageTitleGrad.Parent = titleBar", body)
        self.assertLess(body.index("titleBar.ZIndex = 1"), body.index("pageTitleGrad.Parent = titleBar"))
        self.assertLess(body.index("pageTitleGrad.Parent = titleBar"), body.index('local pageTitleTop = frame(page, "Page title highlight"'))
        self.assertEqual(body.count('Name = "Page title bevel"'), 1)
        self.assertEqual(body.count('Name = "Title bevel"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
