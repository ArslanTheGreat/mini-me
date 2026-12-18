"""NPC pass 20 round 11: blocked walkers stand on a clear spot instead of vanishing"""
import re
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass20Round11(unittest.TestCase):
    def test_blocked_walker_falls_back_to_standing(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            start = code[code.index("function TownFolk.start"):]
            blocked = start.split("if not pathClear(loopPath, occupied) then", 1)[1].split("if not loopPath then", 1)[0]
            self.assertIn("loopPath = nil", blocked, path)
            self.assertNotIn("continue", blocked, path)
            fallback = start.split("if not loopPath then", 1)[1]
            self.assertIn("local sx, sz = findSpot(cfg.x, cfg.z, occupied)", fallback, path)
            self.assertIn("loopPath = nil", start.split("if not loopPath or #loopPath < 2 then", 1)[1].split("if not loopPath then", 1)[0], path)


if __name__ == "__main__":
    unittest.main()
