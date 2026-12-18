"""NPC pass 32 round 09: DeepWell buildPortal guards face PointLight inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local face = part'):code.index('local beam = part')]
                flat = " ".join(block.split())
                self.assertIn('local okFaceLight = pcall(function()', flat, path)
                self.assertIn('local faceLight = Instance.new("PointLight")', flat, path)
                self.assertIn('faceLight.Parent = face', flat, path)

if __name__ == "__main__":
    unittest.main()
