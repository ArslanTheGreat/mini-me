"""Map audit pass 34 round 18: RusticLook.clearOfPads compares a bad pos or radius (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round18(unittest.TestCase):
    def test_look_clear_of_pads_guard(self) -> None:
        for raw in pair("RusticLook"):
            block = raw[raw.index('local function clearOfPads(pos, radius)'):raw.index('-- ------------------------------------------------------------------ 1. repaint')]
            self.assertIn('if typeof(pos) ~= "Vector3" or type(radius) ~= "number"', block)
            self.assertLess(block.index('if typeof(pos) ~= "Vector3" or type(radius) ~= "number"'), block.index('for _, k in ipairs(keepOut) do'), block)
            self.assertIn('return false', block)
            self.assertLess(block.index('return false'), block.index('for _, k in ipairs(keepOut) do'), block)


if __name__ == "__main__":
    unittest.main()
