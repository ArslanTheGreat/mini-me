"""NPC pass 25 round 07: NpcTalk.start guards creating, naming and attaching the new prompt inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round07(unittest.TestCase):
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
                self.assertIn('local okMake = pcall(function() prompt = Instance.new("ProximityPrompt") prompt.Name = "HG_TalkPrompt" prompt.Parent = model end)', flat, path)
                self.assertIn('if not okMake or not prompt then', flat, path)
                self.assertIn('pcall(function() prompt:Destroy() end)', flat, path)
                self.assertIn('prompt = Instance.new("ProximityPrompt")', block, path)
                self.assertIn('prompt.Name = "HG_TalkPrompt"', block, path)
                self.assertIn('prompt.Parent = model', block, path)
                self.assertIn('prompts += 1', block, path)


if __name__ == "__main__":
    unittest.main()
