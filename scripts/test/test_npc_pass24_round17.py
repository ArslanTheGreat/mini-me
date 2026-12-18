"""NPC pass 24 round 17: DeepWell.pulse bumpLight guards the PointLight lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.pulse'):code.index('function DeepWell.cheer')]
                flat = " ".join(block.split())
                self.assertIn('local okLight, item = pcall(function() local item = parent and parent:FindFirstChildOfClass("PointLight") return item end)', flat, path)
                self.assertIn('if not okLight then item = nil end', flat, path)
                self.assertIn('local item = parent and parent:FindFirstChildOfClass("PointLight")', block, path)


if __name__ == "__main__":
    unittest.main()
