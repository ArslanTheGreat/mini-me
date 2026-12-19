"""NPC pass 52 round 13: NpcTalk: the close remote ignores non-string actions and nil players (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round13(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/NpcTalk.luau"), (H.MAP, "Server/NpcTalk.luau")):
            s = H.text(base / rel)
            block = H.section(s, "return remote.OnServerEvent:Connect(function(player, action)", "if okConnect then")
            self.assertIn('if player == nil or type(action) ~= "string" then', block)
            self.assertLess(block.index("type(action)"), block.index('action == "closed"'))
        self.assertEqual(H.text(H.BETA / "server/NpcTalk.luau"), H.text(H.MAP / "Server/NpcTalk.luau"))


if __name__ == "__main__":
    unittest.main()
