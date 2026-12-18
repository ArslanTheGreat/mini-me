"""Map audit pass 34 round 16: RusticLook.groundAt casts a ray with bad or non-finite coords (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round16(unittest.TestCase):
    def test_look_ground_at_guard(self) -> None:
        for raw in pair("RusticLook"):
            block = raw[raw.index('local function groundAt(x, z, top)'):raw.index('-- Is this box clear of built geometry?')]
            self.assertIn('if type(x) ~= "number" or type(z) ~= "number" or type(top) ~= "number"', block)
            self.assertLess(block.index('if type(x) ~= "number" or type(z) ~= "number" or type(top) ~= "number"'), block.index('local ignore = { root }'), block)
            self.assertIn('return nil', block)
            self.assertLess(block.index('return nil'), block.index('local ignore = { root }'), block)


if __name__ == "__main__":
    unittest.main()
