"""Map audit pass 33 round 3: DebugProbe.liveRoot reads Character on a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round3(unittest.TestCase):
    def test_debug_live_root_guard(self) -> None:
        for raw in pair("DebugProbe"):
            block = raw[raw.index('local function liveRoot(player)'):raw.index('function Probe.place(player, cf)')]
            self.assertIn('if typeof(player) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index('for _ = 1, 40 do'), block)
            self.assertIn('return nil, nil', block)
            self.assertLess(block.index('return nil, nil'), block.index('for _ = 1, 40 do'), block)


if __name__ == "__main__":
    unittest.main()
