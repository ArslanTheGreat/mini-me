"""NPC pass 35 round 07: TownFolk.start guards spot Vector3 creation inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round07(unittest.TestCase):
    def test_round07_guard(self) -> None:
        pairs = [
            (H.BETA / "server/TownFolk.luau", H.MAP / "Server/TownFolk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TownFolk.start'):code.index('return TownFolk')]
                flat = " ".join(block.split())
                self.assertIn('local okSpot, spot = pcall(function() local spot = Vector3.new(x, floorY + 3.0, z) return spot end)', flat, path)
                self.assertIn('if not okSpot or not spot then continue end', flat, path)
                self.assertIn('local spot = Vector3.new(x, floorY + 3.0, z)', flat, path)

if __name__ == "__main__":
    unittest.main()
