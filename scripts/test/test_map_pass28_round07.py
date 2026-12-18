"""Map audit pass 28 round 7: TravelDoors.optionsFor reads door.key on a non-table door (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round7(unittest.TestCase):
    def test_options_for_door_guard(self) -> None:
        for raw in pair("TravelDoors"):
            block = raw[raw.index("local function optionsFor"):raw.index("local function nextToken")]
            self.assertIn('local safeDoor = if type(door) == "table" then door else {}', block)
            self.assertIn('local key = if type(safeDoor.key) == "string" then safeDoor.key else ""', block)
            self.assertIn("options:SetTeleportData({ from = game.PlaceId, door = key })", block)
            self.assertNotIn("door = door.key", block)


if __name__ == "__main__":
    unittest.main()
