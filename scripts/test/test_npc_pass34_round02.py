"""NPC pass 34 round 02: DeepWell spawnGirls guards spot offset add inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round02(unittest.TestCase):
    def test_round02_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function spawnGirls'):code.index('function DeepWell.pulse')]
                flat = " ".join(block.split())
                self.assertIn('local okSpot, spot = pcall(function() local spot = DeepWell.PORTAL + offset return spot end)', flat, path)
                self.assertIn('if not okSpot or not spot then continue end', flat, path)
                self.assertIn('local spot = DeepWell.PORTAL + offset', flat, path)

if __name__ == "__main__":
    unittest.main()
