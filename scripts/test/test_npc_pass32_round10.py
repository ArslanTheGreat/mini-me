"""NPC pass 32 round 10: DeepWell buildPortal guards beam PointLight inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local beam = part'):code.index('local board = part')]
                flat = " ".join(block.split())
                self.assertIn('local okBeamLight = pcall(function()', flat, path)
                self.assertIn('local beamLight = Instance.new("PointLight")', flat, path)
                self.assertIn('beamLight.Parent = beam', flat, path)

if __name__ == "__main__":
    unittest.main()
