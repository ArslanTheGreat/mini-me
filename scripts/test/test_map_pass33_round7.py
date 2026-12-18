"""Map audit pass 33 round 7: DebugProbe.creatureCount reads Character on a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round7(unittest.TestCase):
    def test_debug_creature_count_guard(self) -> None:
        for raw in pair("DebugProbe"):
            block = raw[raw.index('local function creatureCount(player)'):raw.index('function Probe.seam()')]
            self.assertIn('if typeof(player) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index('local n, nearest, best = 0, "", 1e9'), block)
            self.assertIn('return 0, "none"', block)
            self.assertLess(block.index('return 0, "none"'), block.index('local n, nearest, best = 0, "", 1e9'), block)


if __name__ == "__main__":
    unittest.main()
