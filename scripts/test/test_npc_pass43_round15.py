"""NPC pass 40 round 15: TownFolk.farFromOccupied guards the spot delta math inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round15(unittest.TestCase):
    def test_round15_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function farFromOccupied'):code.index('local function findSpot')]
                flat = " ".join(block.split())
                self.assertIn('local okDelta, dx, dz = pcall(function() local dx = x - spot.x local dz = z - spot.z return dx, dz end) if not okDelta then dx, dz = 0, 0 end', flat, path)
                self.assertIn('local dx = x - spot.x', block, path)
                self.assertIn('local dz = z - spot.z', block, path)
                self.assertIn('if not okDelta then', block, path)


if __name__ == "__main__":
    unittest.main()
