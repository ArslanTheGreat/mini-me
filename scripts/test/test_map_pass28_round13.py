"""Map audit pass 28 round 13: RusticShapes.isolated reads CFrame on a non-Instance or non-BasePart target (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round13(unittest.TestCase):
    def test_isolated_target_guard(self) -> None:
        for raw in pair("RusticShapes"):
            block = raw[raw.index("local function isolated(t)"):raw.index("local function crownAlreadyThere")]
            self.assertIn('if typeof(t) ~= "Instance" or not t:IsA("BasePart") then', block)
            self.assertIn("return false", block)
            self.assertLess(block.index('if typeof(t) ~= "Instance"'), block.index("OverlapParams.new()"))


if __name__ == "__main__":
    unittest.main()
