"""NPC pass 9 round 12: TownFolk.farFromOccupied skips malformed occupied entries."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round12(unittest.TestCase):

    def test_far_from_occupied_guard(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            far = code[code.index("local function farFromOccupied"):code.index("local function findSpot")]
            self.assertIn('type(spot) == "table" and type(spot.x) == "number" and type(spot.z) == "number"', far, path)
            self.assertIn("spot.x == spot.x and spot.z == spot.z", far, path)
            self.assertIn("math.abs(spot.x) ~= math.huge and math.abs(spot.z) ~= math.huge", far, path)
            self.assertIn("if dx * dx + dz * dz < MIN_SPOT * MIN_SPOT then", far, path)


if __name__ == "__main__":
    unittest.main()
