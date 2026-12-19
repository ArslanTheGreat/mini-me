"""NPC pass 18 round 11: TownFolk.floorAt reads the hit Position inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass18Round11(unittest.TestCase):

    def test_floor_at_hit_position_pcall(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function floorAt"):code.index("local function clearAt")]
            self.assertIn("local okPos, pos = pcall(function()", block, path)
            self.assertIn("return hit.Position", block, path)
            self.assertIn("if not okPos or not pos then", block, path)
            self.assertNotIn("if not hit or not hit.Position then", block, path)


if __name__ == "__main__":
    unittest.main()
