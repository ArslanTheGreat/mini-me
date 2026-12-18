"""NPC pass 33 round 20: DeepWell.cheer guards model Parent read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.cheer'):code.index('function DeepWell.start')]
                flat = " ".join(block.split())
                self.assertIn('local okAlive, alive = pcall(function() return model and model.Parent end)', flat, path)
                self.assertIn('if not okAlive or not alive then return end', flat, path)

if __name__ == "__main__":
    unittest.main()
