"""Map audit pass 28 round 9: TravelDoors.attempt reads Parent on a non-Instance player and door.key on a non-table door (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round9(unittest.TestCase):
    def test_attempt_player_and_door_guard(self) -> None:
        for raw in pair("TravelDoors"):
            block = raw[raw.index("function attempt(player"):raw.index("local function travel")]
            self.assertIn('if typeof(player) ~= "Instance" or type(door) ~= "table" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" or type(door) ~= "table" then'), block.index("local myToken = token or tokens[player]"))
            self.assertIn("return\n\tend", block)


if __name__ == "__main__":
    unittest.main()
