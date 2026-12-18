"""Map audit pass 27 round 1: SeamFloor.start trusts a non-BasePart seam and nil parent (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass27Round1(unittest.TestCase):
    def test_seam_start_guard(self) -> None:
        for raw in pair("SeamFloor"):
            block = raw[raw.index("function SeamFloor.start()"):raw.index("return SeamFloor")]
            self.assertIn('if typeof(seam) ~= "Instance" or not seam:IsA("BasePart") then', block)
            self.assertIn("local params = floorParams({ seam.Parent })", block)
            self.assertIn('local attr = seam.Parent and seam.Parent:GetAttribute("FloorY")', block)
            self.assertNotIn("if not seam then", block)

if __name__ == "__main__":
    unittest.main()
