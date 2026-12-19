"""NPC pass 11 round 09: TownFolk.nearestDoorway guards a malformed query position."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round09(unittest.TestCase):

    def test_nearest_doorway_query_guard(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function nearestDoorway"):code.index("local function clearOfDoors")]
            self.assertIn("local ok, x, z = pcall(function()", block, path)
            self.assertIn("return pos.X, pos.Z", block, path)
            self.assertIn("if ok then", block, path)
            self.assertIn("px, pz = x, z", block, path)
            self.assertNotIn("local px = pos and pos.X", block, path)


if __name__ == "__main__":
    unittest.main()
