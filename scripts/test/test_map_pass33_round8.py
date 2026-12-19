"""Map audit pass 33 round 8: DebugProbe.walkup accepts a non-string girl id (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round8(unittest.TestCase):
    def test_debug_walkup_guard(self) -> None:
        for raw in pair("DebugProbe"):
            block = raw[raw.index('function Probe.walkup(girlId)'):raw.index('local function creatureCount(player)')]
            self.assertIn('if girlId ~= nil and type(girlId) ~= "string" then', block)
            self.assertLess(block.index('if girlId ~= nil and type(girlId) ~= "string" then'), block.index('girlId = girlId or "sable"'), block)
            self.assertIn('girlId = "sable"', block)
            self.assertLess(block.index('girlId = "sable"'), block.index('girlId = girlId or "sable"'), block)


if __name__ == "__main__":
    unittest.main()
