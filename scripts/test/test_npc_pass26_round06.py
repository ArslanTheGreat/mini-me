"""NPC pass 26 round 06: NpcTalk.start guards the duplicate child prompt Name read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round06(unittest.TestCase):
    def test_round06_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okChildName, isPromptChild = pcall(function() if child ~= prompt and child.Name == "HG_TalkPrompt" then return true end return false end)', flat, path)
                self.assertIn('if okChildName and isPromptChild then', flat, path)
                self.assertIn('if child ~= prompt and child.Name == "HG_TalkPrompt" then', block, path)
                self.assertIn('local okChild, isChild = pcall(function()', block, path)


if __name__ == "__main__":
    unittest.main()
