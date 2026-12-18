"""NPC pass 32 round 12: DeepWell buildPortal guards sign TextLabel inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local board = part'):code.index('local signLight =')]
                flat = " ".join(block.split())
                self.assertIn('local okLabel = pcall(function()', flat, path)
                self.assertIn('local label = Instance.new("TextLabel")', flat, path)
                self.assertIn('label.Parent = gui', flat, path)

if __name__ == "__main__":
    unittest.main()
