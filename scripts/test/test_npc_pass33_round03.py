"""NPC pass 33 round 03: DeepWell buildPortal guards ProximityPrompt create and style inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function buildPortal'):code.index('local GIRL_LOOK =')]
                flat = " ".join(block.split())
                self.assertIn('local okPrompt = pcall(function() local prompt = Instance.new("ProximityPrompt")', flat, path)
                self.assertIn('prompt.RequiresLineOfSight = false', flat, path)

if __name__ == "__main__":
    unittest.main()
