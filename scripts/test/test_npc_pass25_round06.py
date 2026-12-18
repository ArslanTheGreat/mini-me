"""NPC pass 25 round 06: NpcTalk.start guards the existing HG_TalkPrompt lookup inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round06(unittest.TestCase):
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
                self.assertIn('local okFindPrompt, prompt = pcall(function() local prompt = model:FindFirstChild("HG_TalkPrompt") return prompt end)', flat, path)
                self.assertIn('if not okFindPrompt then prompt = nil end', flat, path)
                self.assertIn('local prompt = model:FindFirstChild("HG_TalkPrompt")', block, path)
                self.assertIn('local okPrompt, isPrompt = pcall(function()', block, path)


if __name__ == "__main__":
    unittest.main()
