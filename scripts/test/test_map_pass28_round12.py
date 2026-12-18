"""Map audit pass 28 round 12: RusticFinish.cap builds with a non-Vector3 or non-finite position or radius (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round12(unittest.TestCase):
    def test_finish_cap_guard(self) -> None:
        for raw in pair("RusticFinish"):
            block = raw[raw.index("local function cap(pos, radius, s)"):raw.index("function Finish.domes()")]
            self.assertIn('if typeof(pos) ~= "Vector3" or type(radius) ~= "number" or type(s) ~= "number"', block)
            self.assertIn("pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z", block)
            self.assertIn("radius ~= radius or s ~= s or math.abs(radius) == math.huge or math.abs(s) == math.huge then", block)
            self.assertIn("return\n\tend", block)
            self.assertLess(block.index('if typeof(pos) ~= "Vector3"'), block.index("local bands = 5"))


if __name__ == "__main__":
    unittest.main()
