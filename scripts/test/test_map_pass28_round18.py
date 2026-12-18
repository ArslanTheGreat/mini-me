"""Map audit pass 28 round 18: RusticForms.isBark reads channels on a non-Color3 colour (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round18(unittest.TestCase):
    def test_is_bark_colour_guard(self) -> None:
        for raw in pair("RusticForms"):
            block = raw[raw.index("local function isBark(c)"):raw.index("local function looksLikeCanopy")]
            self.assertIn('if typeof(c) ~= "Color3" then', block)
            self.assertIn("return false", block)
            self.assertLess(block.index('if typeof(c) ~= "Color3" then'), block.index("c.R > c.B + 0.04"))


if __name__ == "__main__":
    unittest.main()
