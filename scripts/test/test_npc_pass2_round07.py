"""NPC pass 2 round 7: placement keeps new spots at least 10 studs from already placed people."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round07(unittest.TestCase):
    def test_findspot_respects_occupied_spots(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local MIN_SPOT = 10", code, path)
            self.assertIn("local function farFromOccupied", code, path)
            self.assertIn("farFromOccupied(cx, cz, occupied or {})", code, path)
            self.assertIn("findSpot(cfg.x, cfg.z, occupied)", code, path)
            self.assertIn("table.insert(occupied", code, path)
            find = code[code.index("local function findSpot"):code.index("local started = false")]
            self.assertIn("occupied", find, path)


if __name__ == "__main__":
    unittest.main()
