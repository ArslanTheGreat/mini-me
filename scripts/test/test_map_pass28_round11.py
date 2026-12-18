"""Map audit pass 28 round 11: RusticFinish.seed reads X/Y/Z on a non-Vector3 or non-finite position (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round11(unittest.TestCase):
    def test_finish_seed_guard(self) -> None:
        for raw in pair("RusticFinish"):
            block = raw[raw.index("local function seed(pos)"):raw.index("local DOME_NAMES")]
            self.assertIn('if typeof(pos) ~= "Vector3" then', block)
            self.assertIn("pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z", block)
            self.assertIn("math.abs(pos.X) == math.huge", block)
            self.assertIn("return 0", block)
            self.assertLess(block.index('if typeof(pos) ~= "Vector3" then'), block.index("pos.X * 2.3"))


if __name__ == "__main__":
    unittest.main()
