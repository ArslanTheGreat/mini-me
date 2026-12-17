"""Pass 7 round 12: filter layout treats an infinite screen height as 480."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass7Round12(unittest.TestCase):
    def test_filter_height_infinity_guard(self) -> None:
        body = src()
        block = body[body.index("local function layoutFilters()"):body.index("local boundCamera = nil")]
        pinned = "\tlocal screenH = math.max(page.AbsoluteSize.Y, (camera and camera.ViewportSize.Y) or 480)\n\tif screenH ~= screenH or screenH < 1 then\n\t\tscreenH = 480\n\tend"
        clean = "\tif screenH == math.huge then\n\t\tscreenH = 480\n\tend"
        self.assertIn(pinned + "\n" + clean, block)
        self.assertLess(block.index(clean), block.index("local scrollH = math.max(80, screenH - scrollY - 60)"))
        self.assertEqual(body.count("if screenH == math.huge then"), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
