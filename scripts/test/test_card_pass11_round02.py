"""Pass 11 round 2: the collection binder gets a quiet rule under the hint row."""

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


class CardPass11Round02(unittest.TestCase):
    def test_binder_header_rule(self) -> None:
        body = src(CLIENT)
        clean = (
            'local binderRule = Instance.new("Frame")\n'
            'binderRule.Name = "Binder rule"\n'
            'binderRule.Position = UDim2.new(0, HudLayout.MARGIN, 0, 51)\n'
            'binderRule.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, 1)\n'
            'binderRule.BackgroundColor3 = Color3.fromRGB(70, 62, 58)\n'
            'binderRule.BackgroundTransparency = 0.5\n'
            'binderRule.BorderSizePixel = 0\n'
            'binderRule.ZIndex = 31\n'
            'binderRule.Parent = page'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('pageHint.Parent = page'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local pageClose = CloseButton.make(page)'))
        self.assertEqual(body.count('"Binder rule"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
