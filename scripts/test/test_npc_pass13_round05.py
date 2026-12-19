"""NPC pass 13 round 05: TownFolk.start validates loop waypoints with pathPointOk"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round05(unittest.TestCase):

    def test_loop_waypoint_guard(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index('if type(cfg.loop) == "table" then'):code.index("if not loopPath or #loopPath < 2 then")]
            self.assertIn("if not pathPointOk(wp) then", block, path)
            self.assertLess(block.index("if not pathPointOk(wp) then"), block.index("local y = floorAt(wp.X, wp.Z, 20)"), path)
            self.assertIn("loopPath = nil", block.split("if not pathPointOk(wp) then", 1)[1].split("local y = floorAt", 1)[0], path)


if __name__ == "__main__":
    unittest.main()
