"""NPC pass 34 round 01: DeepWell buildGirl guards People.build call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildGirl'):code.index('DeepWell.girls = {}')]
                flat = " ".join(block.split())
                self.assertIn('local okBuild, model = pcall(function() local model = People.build({', flat, path)
                self.assertIn('if not okBuild or not model then return nil end', flat, path)

if __name__ == "__main__":
    unittest.main()
