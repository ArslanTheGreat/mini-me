"""NPC pass 18 round 16 refreshed: PlayerRemoving releases this player's hold safely."""
from __future__ import annotations
import unittest
from scripts.test import npc_v794_helpers as H
class NpcPass18Round16(unittest.TestCase):
    def test_player_removing_said_isa_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("Players.PlayerRemoving:Connect(function(player)"):code.index("wiredRemote = remote")]
            self.assertIn("releaseHold(player, previous.who)", block, path)
            self.assertIn("releaseStaleTalks(player, nil)", block, path)
            self.assertNotIn('previous.who:SetAttribute("HG_TalkHold", nil)', block, path)
if __name__ == "__main__":
    unittest.main()
