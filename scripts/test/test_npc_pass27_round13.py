"""NPC pass 27 round 13: People.build guards the humanoid, head and torso lookups inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function rigOf')]
                flat = " ".join(block.split())
                self.assertIn('local okLookups, humanoid, head, torso = pcall(function() local humanoid = model:FindFirstChildOfClass("Humanoid") local head = model:FindFirstChild("Head") local torso = model:FindFirstChild("Torso") return humanoid, head, torso end)', flat, path)
                self.assertIn('if not okLookups then humanoid, head, torso = nil, nil, nil end', flat, path)
                self.assertIn('local humanoid = model:FindFirstChildOfClass("Humanoid")', block, path)
                self.assertIn('local head = model:FindFirstChild("Head")', block, path)
                self.assertIn('local torso = model:FindFirstChild("Torso")', block, path)


if __name__ == "__main__":
    unittest.main()
