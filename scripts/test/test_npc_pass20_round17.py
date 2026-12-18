"""NPC pass 20 round 17: TownFolk findSpot ring reaches 15 studs for crowded areas"""
import re
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass20Round17(unittest.TestCase):
    def test_findspot_outer_ring_reaches_15(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            find = code[code.index("local function findSpot"):code.index("function TownFolk.start")]
            ring = find[find.index("local ring = {"):find.index("for _, off in ipairs(ring)")]
            for off in ("{ 15, 0 }", "{ -15, 0 }", "{ 0, 15 }", "{ 0, -15 }", "{ 15, 15 }", "{ -15, 15 }", "{ 15, -15 }", "{ -15, -15 }"):
                self.assertIn(off, ring, path)
            self.assertIn("local MIN_SPOT = 10", code, path)


if __name__ == "__main__":
    unittest.main()
