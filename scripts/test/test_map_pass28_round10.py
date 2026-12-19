"""Map audit pass 28 round 10: TravelDoors.watchArrival calls joinSource on a non-Instance player and reads a non-table layout (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round10(unittest.TestCase):
    def test_watch_arrival_guards(self) -> None:
        for raw in pair("TravelDoors"):
            block = raw[raw.index("local function watchArrival"):raw.index("local function refusalOf")]
            self.assertIn('if typeof(player) ~= "Instance" or type(layout) ~= "table" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" or type(layout) ~= "table" then'), block.index("local from, doorKey = joinSource(player)"))
            self.assertIn("return\n\tend", block)


if __name__ == "__main__":
    unittest.main()
