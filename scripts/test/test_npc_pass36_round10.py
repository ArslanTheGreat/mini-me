"""NPC pass 36 round 10: NpcTalk clickSpeak guards second press last clear inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass36Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function clickSpeak(player, model)'):code.index('local function attachClick(model)')]
                flat = " ".join(block.split())
                self.assertIn('if previous and previous.who == model and recent and now - previousAt < NpcTalk.SECOND_PRESS then pcall(function() last[player] = nil end)', flat, path)


if __name__ == "__main__":
    unittest.main()
