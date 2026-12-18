"""NPC pass 9 round 09: TownFolk.floorAt rejects a non-finite raycast hit height."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round09(unittest.TestCase):

    def test_floor_hit_finite(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            floor = code[code.index("local function floorAt"):code.index("local function clearAt")]
            # Pass 18 source commit a8b8ad584: the hit Position read is guarded inside pcall.
            self.assertIn("if not hit then", floor, path)
            self.assertIn("local okPos, pos = pcall(function()", floor, path)
            self.assertIn("return hit.Position", floor, path)
            self.assertIn("if not okPos or not pos then", floor, path)
            self.assertIn("local y = pos.Y", floor, path)
            self.assertIn("math.abs(y) == math.huge", floor, path)
            self.assertNotIn("return if hit then hit.Position.Y else nil", floor, path)


if __name__ == "__main__":
    unittest.main()
