"""Pass 2 round 9: static neutral vertical gradient on the title bar adds stone depth."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARD.read_text(encoding="utf-8")


class CardPass2Round09(unittest.TestCase):
    def test_title_gradient_is_static_and_neutral(self) -> None:
        body = src()
        self.assertIn('local titleGrad = Instance.new("UIGradient")', body)
        self.assertIn('titleGrad.Name = "Title bevel"', body)
        m = re.search(r'titleGrad\.Color = ColorSequence\.new\(Color3\.fromRGB\((\d+), (\d+), (\d+)\), Color3\.fromRGB\((\d+), (\d+), (\d+)\)\)', body)
        self.assertIsNotNone(m)
        vals = [int(v) for v in m.groups()]
        for i in (0, 3):
            r, g, b = vals[i:i + 3]
            self.assertLessEqual(max(r, g, b) - min(r, g, b), 24, "neutral stone gradient")
        self.assertIn("titleGrad.Rotation = 90", body)
        self.assertIn("titleGrad.Parent = titleBar", body)
        self.assertNotIn("TweenService", body)
        for banned in ("rainbow", "halo", "glow"):
            self.assertNotIn(banned, body.lower())
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
