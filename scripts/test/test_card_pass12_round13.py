"""Pass 12 round 13: each family filter button gets a quiet top highlight."""

from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"
COMP = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
MAP_COMP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"
TESTS = ROOT / "scripts" / "test"


def src(path=CLIENT):
    return path.read_text(encoding="utf-8")


class CardPass12Round13(unittest.TestCase):
    def test_filter_button_top_highlight(self) -> None:
        body = src(CLIENT)
        clean = '\tlocal filterTop = Instance.new("Frame")\n\tfilterTop.Name = "Filter top"\n\tfilterTop.Position = UDim2.fromScale(0.06, 0.06)\n\tfilterTop.Size = UDim2.fromScale(0.88, 0.04)\n\tfilterTop.BackgroundColor3 = Color3.fromRGB(186, 176, 158)\n\tfilterTop.BackgroundTransparency = 0.72\n\tfilterTop.BorderSizePixel = 0\n\tfilterTop.ZIndex = 33\n\tfilterTop.Parent = b'
        self.assertIn(clean, body)
        self.assertLess(body.index('\tst.Parent = b\n'), body.index(clean))
        self.assertLess(body.index(clean), body.index('\tb.Activated:Connect(function()'))
        self.assertEqual(body.count('Filter top'), 1)
        self.assertEqual(CLIENT.read_text(encoding='utf-8'), MAP_CLIENT.read_text(encoding='utf-8'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
