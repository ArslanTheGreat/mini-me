"""Map audit pass 34 round 17: RusticLook.freeAt queries a box with bad cf, size or tolerance (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round17(unittest.TestCase):
    def test_look_free_at_guard(self) -> None:
        for raw in pair("RusticLook"):
            block = raw[raw.index('local function freeAt(cf, size, tolerance)'):raw.index('-- Prompt pads and doorway thresholds: decoration keeps 6 studs away from these.')]
            self.assertIn('if typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3"', block)
            self.assertLess(block.index('if typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3"'), block.index('local params = OverlapParams.new()'), block)
            self.assertIn('return false, 0', block)
            self.assertLess(block.index('return false, 0'), block.index('local params = OverlapParams.new()'), block)


if __name__ == "__main__":
    unittest.main()
