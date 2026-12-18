"""Map audit pass 30 round 10: BibleSweep.skipped walks Parent on a non-Instance (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass30Round10(unittest.TestCase):
    def test_skipped_instance_guard(self) -> None:
        for raw in pair("BibleSweep"):
            block = raw[raw.index('local function skipped('):raw.index('local function keyOf(')]
            self.assertIn('if typeof(d) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(d) ~= "Instance" then'), block.index('if isCharacter(d) then'), block)
            self.assertIn('return true', block)
            self.assertLess(block.index('return true'), block.index('if isCharacter(d) then'), block)


if __name__ == "__main__":
    unittest.main()
