"""Map audit pass 33 round 20: RusticFinish.petals reads XYZ on bad pos, size or seed (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round20(unittest.TestCase):
    def test_rustic_finish_petals_guard(self) -> None:
        for raw in pair("RusticFinish"):
            block = raw[raw.index('local function petals(pos, size, s)'):raw.index('local function goods(pos, size, s)')]
            self.assertIn('if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number"', block)
            self.assertLess(block.index('if typeof(pos) ~= "Vector3" or typeof(size) ~= "Vector3" or type(s) ~= "number"'), block.index('local w = math.max(size.X, 0.6)'), block)
            self.assertIn('return', block)
            self.assertLess(block.index('return'), block.index('local w = math.max(size.X, 0.6)'), block)


if __name__ == "__main__":
    unittest.main()
