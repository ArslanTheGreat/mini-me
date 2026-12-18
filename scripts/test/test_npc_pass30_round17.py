"""NPC pass 30 round 17: TownFolk findSpot guards floorAt call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass30Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function findSpot'):code.index('local MAX_PATH_SAMPLES')]
                flat = " ".join(block.split())
                self.assertIn('local okFy, fy = pcall(floorAt, %s, 20)' % ("cx, cz" if "cx, cz" in flat else "sx, sz"), flat, path)
                self.assertIn('if not okFy then fy = nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
