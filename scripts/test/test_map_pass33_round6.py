"""Map audit pass 33 round 6: DebugProbe.metCount calls mod.state on a bad module or player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round6(unittest.TestCase):
    def test_debug_met_count_guard(self) -> None:
        for raw in pair("DebugProbe"):
            block = raw[raw.index('local function metCount(mod, player)'):raw.index('function Probe.walkup(girlId)')]
            self.assertIn('if type(mod) ~= "table" or typeof(player) ~= "Instance" then', block)
            self.assertLess(block.index('if type(mod) ~= "table" or typeof(player) ~= "Instance" then'), block.index('local s = mod.state(player)'), block)
            self.assertIn('return 0, { girls = {} }', block)
            self.assertLess(block.index('return 0, { girls = {} }'), block.index('local s = mod.state(player)'), block)


if __name__ == "__main__":
    unittest.main()
