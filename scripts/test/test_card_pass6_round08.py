"""Pass 6 round 8: filter layout treats zero, negative and infinite screen width as 320."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass6Round08(unittest.TestCase):
    def test_filter_width_floor_guard(self) -> None:
        body = src()
        block = body[body.index("local function layoutFilters()"):body.index("local boundCamera = nil")]
        pinned = "\tlocal screenW = math.max(page.AbsoluteSize.X, (camera and camera.ViewportSize.X) or 320)\n\tif screenW ~= screenW then\n\t\tscreenW = 320\n\tend"
        clean = "\tif screenW < 1 or screenW == math.huge then\n\t\tscreenW = 320\n\tend"
        self.assertIn(pinned, block)
        self.assertIn(pinned + "\n" + clean, block)
        self.assertLess(block.index(clean), block.index("local width = math.max(FILTER_MIN_W"))
        self.assertEqual(body.count("if screenW < 1 or screenW == math.huge then"), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
