"""NPC pass 35 round 09: NpcTalk clickSpeak guards last press write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round09(unittest.TestCase):
    def test_round09_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function clickSpeak'):code.index('local function attachClick')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() last[player] = { who = model, at = now } end)', flat, path)

if __name__ == "__main__":
    unittest.main()
