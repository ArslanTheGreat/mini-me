"""Map audit pass 33 round 13: TestHarness.fix reads children on a non-Instance character (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round13(unittest.TestCase):
    def test_harness_fix_guard(self) -> None:
        for raw in pair("TestHarness"):
            block = raw[raw.index('function Harness.fix(char)'):raw.index('function Harness.start()')]
            self.assertIn('if typeof(char) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(char) ~= "Instance" then'), block.index('local h = char and char:FindFirstChildOfClass("Humanoid")'), block)
            self.assertIn('return nil', block)
            self.assertLess(block.index('return nil'), block.index('local h = char and char:FindFirstChildOfClass("Humanoid")'), block)


if __name__ == "__main__":
    unittest.main()
