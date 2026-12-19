"""NPC pass 26 round 07: NpcTalk.start guards the nested descendant prompt Name read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round07(unittest.TestCase):
    def test_round07_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okNestedName, isNestedPrompt = pcall(function() if d ~= prompt and d.Name == "HG_TalkPrompt" then return true end return false end)', flat, path)
                self.assertIn('if okNestedName and isNestedPrompt then', flat, path)
                self.assertIn('if d ~= prompt and d.Name == "HG_TalkPrompt" then', block, path)
                self.assertIn('if okNested and isNested then', block, path)


if __name__ == "__main__":
    unittest.main()
