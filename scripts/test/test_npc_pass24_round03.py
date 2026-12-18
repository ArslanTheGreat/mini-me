"""NPC pass 24 round 03: TalkBox guards box.Visible reads in watch, Escape and CharacterRemoving inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okOpen, open = pcall(function() return not box or not box.Visible end)', flat, path)
                self.assertIn('if not okOpen or open then return end', flat, path)
                self.assertIn('local okEscape, escapeVisible = pcall(function() return input.KeyCode == Enum.KeyCode.Escape and box and box.Visible end)', flat, path)
                self.assertIn('if okEscape and escapeVisible then TalkBox.hide() end', flat, path)
                self.assertIn('local okVisible, visible = pcall(function() if box and box.Visible then return true end return false end)', flat, path)
                self.assertIn('if okVisible and visible then TalkBox.hide() end', flat, path)
                self.assertIn('return not box or not box.Visible', block, path)
                self.assertIn('input.KeyCode == Enum.KeyCode.Escape and box and box.Visible', block, path)
                self.assertIn('if box and box.Visible then', block, path)


if __name__ == "__main__":
    unittest.main()
