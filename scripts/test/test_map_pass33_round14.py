"""Map audit pass 33 round 14: TestHarness.start watch reads Character on a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round14(unittest.TestCase):
    def test_harness_start_watch_guard(self) -> None:
        for raw in pair("TestHarness"):
            block = raw[raw.index('function Harness.start()'):raw.index('return Harness')]
            self.assertIn('if typeof(player) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index('if player.Character then'), block)
            self.assertIn('return', block)
            self.assertLess(block.index('return'), block.index('if player.Character then'), block)


if __name__ == "__main__":
    unittest.main()
