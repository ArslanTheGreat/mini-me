"""Map audit pass 30 round 5: BibleSweep.insideSeam walks ancestors on a non-Instance part (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass30Round5(unittest.TestCase):
    def test_inside_seam_part_guard(self) -> None:
        for raw in pair("BibleSweep"):
            block = raw[raw.index('local function insideSeam('):raw.index('local function roleOf(')]
            self.assertIn('if typeof(part) ~= "Instance" or not part:IsA("BasePart") then', block)
            self.assertLess(block.index('if typeof(part) ~= "Instance" or not part:IsA("BasePart") then'), block.index('part:FindFirstAncestorOfClass("Model")'), block)
            self.assertIn('return nil', block)
            self.assertLess(block.index('return nil'), block.index('part:FindFirstAncestorOfClass("Model")'), block)


if __name__ == "__main__":
    unittest.main()
