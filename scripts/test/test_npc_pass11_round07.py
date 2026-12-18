"""NPC pass 11 round 07: TownFolk.farFromOccupied accepts a non-table occupied list."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round07(unittest.TestCase):

    def test_far_from_occupied_container(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            far = code[code.index("local function farFromOccupied"):code.index("local function findSpot")]
            self.assertIn('if type(occupied) ~= "table" then', far, path)
            self.assertIn("return true", far, path)
            self.assertIn("for _, spot in ipairs(occupied or {}) do", far, path)


if __name__ == "__main__":
    unittest.main()
