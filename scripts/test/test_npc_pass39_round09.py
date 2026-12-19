"""NPC pass 38 round 09: NpcTalk.start guards the prompt Name check inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function NpcTalk.start'):code.index('NpcTalk.dressed = dressed')]
                flat = " ".join(block.split())
                self.assertIn('local okKeep, keepObjectText = pcall(function() local keepObjectText = prompt and prompt.Name == "TalkPrompt" return keepObjectText end)', flat, path)
                self.assertIn('if not okKeep then keepObjectText = false else keepObjectText = keepObjectText == true end', flat, path)
                self.assertIn('local keepObjectText = prompt and prompt.Name == "TalkPrompt"', block, path)
                self.assertIn('keepObjectText = keepObjectText == true', block, path)


if __name__ == "__main__":
    unittest.main()
