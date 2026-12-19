"""Map audit pass 33 round 17: TreeDepth.start OnInvoke compares a non-string action (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round17(unittest.TestCase):
    def test_treedepth_start_guard(self) -> None:
        for raw in pair("TreeDepth"):
            block = raw[raw.index('function TreeDepth.start()'):raw.index('return TreeDepth')]
            self.assertIn('if type(action) ~= "string" then', block)
            self.assertLess(block.index('if type(action) ~= "string" then'), block.index('if action == "Rebuild" or action == "Count" then'), block)
            self.assertIn('return nil', block)
            self.assertLess(block.index('return nil'), block.index('if action == "Rebuild" or action == "Count" then'), block)


if __name__ == "__main__":
    unittest.main()
