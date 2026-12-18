"""NPC pass 34 round 10: NpcTalk.start guards start log print inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass34Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                start = code.index('NpcTalk.dressed = dressed')
                block = code[start:code.index('return dressed', start)]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() print(string.format("[NpcTalk] %d people have a Talk prompt, %d prompts made, %d lines at most", dressed, prompts, NpcTalk.MAX_LINES)) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
