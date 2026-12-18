"""NPC pass 14 round 07: TownFolk.nearestDoorway reads door Position inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round07(unittest.TestCase):

    def test_nearest_doorway_position_pcall(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function nearestDoorway"):code.index("local function clearOfDoors")]
            # Pass 16 source commit aba5500e: door Parent is read inside pcall before the position check.
            self.assertIn("local okParent, alive = pcall(function()", block, path)
            self.assertIn("if okParent and alive then", block, path)
            self.assertIn("local okPos, here = pcall(function()", block, path)
            self.assertIn("return d.Position", block, path)
            self.assertIn("if okPos and here and finite(here.X) and finite(here.Y) and finite(here.Z) then", block, path)
            self.assertNotIn("if d and d.Parent and d.Position then", block, path)


if __name__ == "__main__":
    unittest.main()
