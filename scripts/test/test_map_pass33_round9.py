"""Map audit pass 33 round 9: DebugProbe.death watch reads Humanoid on a non-Instance character (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round9(unittest.TestCase):
    def test_debug_death_watch_guard(self) -> None:
        for raw in pair("DebugProbe"):
            block = raw[raw.index('function Probe.death()'):raw.index('function Probe.loop()')]
            self.assertIn('if typeof(character) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(character) ~= "Instance" then'), block.index('local h = character:FindFirstChildOfClass("Humanoid")'), block)
            self.assertIn('return', block)
            self.assertLess(block.index('return'), block.index('local h = character:FindFirstChildOfClass("Humanoid")'), block)


if __name__ == "__main__":
    unittest.main()
