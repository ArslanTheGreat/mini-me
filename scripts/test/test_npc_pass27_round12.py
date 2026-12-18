"""NPC pass 27 round 12: People.build guards the person model Name write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/People.luau", H.MAP / "Server/People.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function People.build'):code.index('local function rigOf')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() model.Name = "Person_" .. idText end)', flat, path)
                self.assertIn('model.Name = "Person_" .. idText', block, path)
                self.assertIn('local humanoid = model:FindFirstChildOfClass("Humanoid")', block, path)


if __name__ == "__main__":
    unittest.main()
