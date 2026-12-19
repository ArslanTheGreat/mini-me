"""NPC pass 52 round 15: NpcTalk: clickSpeak ignores an event without a player before state writes (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round15(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/NpcTalk.luau"), (H.MAP, "Server/NpcTalk.luau")):
            s = H.text(base / rel)
            block = H.section(s, "local function clickSpeak(player, model)", "local okRemote")
            self.assertIn("if player == nil then", block)
            self.assertIn("return", block)
        self.assertEqual(H.text(H.BETA / "server/NpcTalk.luau"), H.text(H.MAP / "Server/NpcTalk.luau"))


if __name__ == "__main__":
    unittest.main()
