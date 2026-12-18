"""NPC pass 16 round 05: TownFolk.nearestDoorway guards the door Parent read inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round05(unittest.TestCase):

    def test_nearest_doorway_parent_pcall(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function nearestDoorway"):code.index("local function clearOfDoors")]
            self.assertIn("local okParent, alive = pcall(function()", block, path)
            self.assertIn("return d.Parent", block, path)
            self.assertIn("if okParent and alive then", block, path)


if __name__ == "__main__":
    unittest.main()
