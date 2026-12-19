"""Map audit pass 26 round 17: HG_ReturnToTown.waitFor calls FindFirstChild on a non-Instance parent (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round17(unittest.TestCase):
    def test_return_wait_parent_guard(self) -> None:
        raw = (MAP / "Top" / "HG_ReturnToTown.luau").read_text(encoding="utf-8")
        block = raw[raw.index("local function waitFor"):raw.index('local model = waitFor')]
        self.assertIn('if typeof(parent) ~= "Instance" then', block)
        self.assertIn("return nil", block)
        self.assertLess(block.index('if typeof(parent) ~= "Instance" then'), block.index("pcall(function()"))

if __name__ == "__main__":
    unittest.main()
