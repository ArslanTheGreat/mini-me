"""Map audit pass 33 round 1: DebugProbe.fresh indexes a bad folder name (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round1(unittest.TestCase):
    def test_debug_fresh_guard(self) -> None:
        for raw in pair("DebugProbe"):
            block = raw[raw.index('local function fresh(name)'):raw.index('local function line(text)')]
            self.assertIn('if type(name) ~= "string" then', block)
            self.assertLess(block.index('if type(name) ~= "string" then'), block.index('local old = workspace:FindFirstChild(name)'), block)
            self.assertIn('return false', block)
            self.assertLess(block.index('return false'), block.index('local old = workspace:FindFirstChild(name)'), block)


if __name__ == "__main__":
    unittest.main()
