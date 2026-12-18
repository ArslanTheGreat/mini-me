"""NPC pass 32 round 13: TownFolk.findSpot guards clearAt call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function findSpot'):code.index('local MAX_PATH_SAMPLES')]
                flat = " ".join(block.split())
                self.assertIn('local okSpotClear, spotClear = pcall(clearAt, cx, fy, cz)', flat, path)
                self.assertIn('if fy and okSpotClear and spotClear and', flat, path)

if __name__ == "__main__":
    unittest.main()
