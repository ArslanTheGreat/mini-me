"""NPC pass 52 round 12 refreshed: leave releases all of this player's holds."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("NpcTalk"):
            s=H.text(p)
            block=s
            block=block[block.index("Players.PlayerRemoving:Connect(function(player)"):block.index("Players.PlayerAdded")]
            self.assertIn("releaseHold(player, previous.who)", block, p)
            self.assertIn("releaseStaleTalks(player, nil)", block, p)
        self.assertEqual(H.text(H.BETA / "server/NpcTalk.luau"), H.text(H.MAP / "Server/NpcTalk.luau"))
if __name__ == "__main__":
    unittest.main()
