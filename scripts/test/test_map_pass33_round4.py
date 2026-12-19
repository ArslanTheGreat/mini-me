"""Map audit pass 33 round 4: DebugProbe.place trusts a bad player or CFrame (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round4(unittest.TestCase):
    def test_debug_place_guard(self) -> None:
        for raw in pair("DebugProbe"):
            block = raw[raw.index('function Probe.place(player, cf)'):raw.index('local function cards()')]
            self.assertIn('if typeof(player) ~= "Instance" or typeof(cf) ~= "CFrame" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" or typeof(cf) ~= "CFrame" then'), block.index('for attempt = 1, 12 do'), block)
            self.assertIn('return false, 0, nil', block)
            self.assertLess(block.index('return false, 0, nil'), block.index('for attempt = 1, 12 do'), block)


if __name__ == "__main__":
    unittest.main()
