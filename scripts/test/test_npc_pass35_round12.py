"""NPC pass 35 round 12: NpcTalk.start guards dressed count write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('pcall(function() NpcTalk.dressed = dressed end)'):code.index('return dressed')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() NpcTalk.dressed = dressed end)', flat, path)

if __name__ == "__main__":
    unittest.main()
