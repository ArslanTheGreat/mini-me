"""NPC pass 32 round 11: DeepWell buildPortal guards sign SurfaceGui inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local board = part'):code.index('local signLight =')]
                flat = " ".join(block.split())
                self.assertIn('local okGui = pcall(function()', flat, path)
                self.assertIn('local gui = Instance.new("SurfaceGui")', flat, path)
                self.assertIn('gui.Parent = board', flat, path)

if __name__ == "__main__":
    unittest.main()
