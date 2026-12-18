"""NPC pass 29 round 07: NpcTalk triggered handler guards the old speaker Parent check inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass29Round07(unittest.TestCase):
    def test_round07_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function NpcTalk.start'):code.index('NpcTalk.dressed = dressed')]
                flat = " ".join(block.split())
                self.assertIn('local okOldSpeaker, isOldSpeaker = pcall(function() if previous and previous.who and previous.who ~= model and previous.who.Parent then return true end return false end)', flat, path)
                self.assertIn('if okOldSpeaker and isOldSpeaker then local oldSaid = previous.who:FindFirstChild("HG_LastLine")', flat, path)
                self.assertIn('previous.who ~= model and previous.who.Parent then', block, path)
                self.assertIn('local oldSaid = previous.who:FindFirstChild("HG_LastLine")', block, path)


if __name__ == "__main__":
    unittest.main()
