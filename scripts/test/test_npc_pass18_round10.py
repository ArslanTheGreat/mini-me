"""NPC pass 18 round 10: TownFolk.nearestDoorway guards the door Name read inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round10(unittest.TestCase):

    def test_nearest_doorway_name_pcall(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function nearestDoorway"):code.index("local function clearOfDoors")]
            self.assertIn("local okName, doorName = pcall(function()", block, path)
            self.assertIn("return d.Name", block, path)
            self.assertIn('best = if okName and type(doorName) == "string" then doorName else "none"', block, path)
            self.assertNotIn("best = d.Name", block, path)


if __name__ == "__main__":
    unittest.main()
