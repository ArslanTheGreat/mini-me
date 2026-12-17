"""Pass 5 round 16: the collection scroll keeps a usable height on short phones and ignores NaN widths."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass5Round16(unittest.TestCase):
    def test_layout_filters_short_height_floor(self) -> None:
        body = src()
        block = body[body.index("local function layoutFilters()"):body.index("layoutFilters()\n\ntask.spawn")]
        self.assertIn("\tlocal screenW = math.max(page.AbsoluteSize.X, (camera and camera.ViewportSize.X) or 320)\n\tif screenW ~= screenW then\n\t\tscreenW = 320\n\tend", block)
        self.assertIn("\tlocal screenH = math.max(page.AbsoluteSize.Y, (camera and camera.ViewportSize.Y) or 480)", block)
        self.assertIn("\tif screenH ~= screenH or screenH < 1 then\n\t\tscreenH = 480\n\tend", block)
        self.assertIn("\tlocal scrollH = math.max(80, screenH - scrollY - 60)", block)
        self.assertIn("\tscroll.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 0, scrollH)", block)
        self.assertNotIn("\tscroll.Size = UDim2.new(1, -HudLayout.MARGIN * 2, 1, -(scrollY + 60))", block)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
