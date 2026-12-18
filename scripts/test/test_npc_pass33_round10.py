"""NPC pass 33 round 10: TownFolk.findSpot guards farFromOccupied call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function findSpot'):code.index('local MAX_PATH_SAMPLES')]
                flat = " ".join(block.split())
                self.assertIn('local okFar, farOk = pcall(function() local fn = farFromOccupied(cx, cz, occupied or {}) return fn end)', flat, path)
                self.assertIn('and okFar and farOk and okSpotDoor and spotDoor then', flat, path)

if __name__ == "__main__":
    unittest.main()
