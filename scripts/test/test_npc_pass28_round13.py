"""NPC pass 28 round 13: DeepWell.start guards control OnInvoke assignment inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                block = code[code.index('function DeepWell.start()'):]
                flat = " ".join(block.split())
                self.assertIn('local okInvoke = pcall(function() control.OnInvoke = function(action, player)', flat, path)
                self.assertIn('if not okInvoke then control = nil end', flat, path)
                self.assertIn('control.OnInvoke = function', block, path)

if __name__ == "__main__":
    unittest.main()
