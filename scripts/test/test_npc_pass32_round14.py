"""NPC pass 32 round 14: TownFolk.findSpot guards clearOfDoors call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function findSpot'):code.index('local MAX_PATH_SAMPLES')]
                flat = " ".join(block.split())
                self.assertIn('local okSpotDoor, spotDoor = pcall(function() local fn = clearOfDoors(cx, cz) return fn end)', flat, path)
                self.assertIn('and okSpotDoor and spotDoor then', flat, path)

if __name__ == "__main__":
    unittest.main()
