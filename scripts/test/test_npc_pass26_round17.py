"""NPC pass 26 round 17: DeepWell.buildPortal guards the portal prompt and portal model attachments inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('pcall(function() prompt.Parent = model:FindFirstChild("Portal step") end)', flat, path)
                self.assertIn('pcall(function() model.Parent = workspace end)', flat, path)
                self.assertIn('prompt.Parent = model:FindFirstChild("Portal step")', block, path)
                self.assertIn('model.Parent = workspace', block, path)


if __name__ == "__main__":
    unittest.main()
