"""NPC pass 26 round 08: NpcTalk.start guards the orphan prompt Name read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okOrphan, isOrphanPrompt = pcall(function() if item.Name == "HG_TalkPrompt" and okItem and isPrompt then return true end return false end)', flat, path)
                self.assertIn('if okOrphan and isOrphanPrompt then', flat, path)
                self.assertIn('if item.Name == "HG_TalkPrompt" and okItem and isPrompt then', block, path)
                self.assertIn('local okItem, isPrompt = pcall(function()', block, path)


if __name__ == "__main__":
    unittest.main()
