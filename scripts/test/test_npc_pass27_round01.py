"""NPC pass 27 round 01: TalkBox startup guards the Escape InputBegan connection inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okInput = pcall(function() UserInputService.InputBegan:Connect(function(input, processed)', flat, path)
                self.assertIn('if okEscape and escapeVisible then TalkBox.hide() end', flat, path)
                self.assertIn('UserInputService.InputBegan:Connect(function(input, processed)', block, path)
                self.assertIn('box.Visible', block, path)


if __name__ == "__main__":
    unittest.main()
