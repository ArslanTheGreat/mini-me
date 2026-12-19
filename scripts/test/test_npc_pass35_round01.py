"""NPC pass 35 round 01: DeepWell.pulse guards light restore task.delay inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.pulse'):code.index('function DeepWell.cheer')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() task.delay(1.4, function()', flat, path)
                self.assertIn('if item.Parent then', flat, path)

if __name__ == "__main__":
    unittest.main()
