"""NPC pass 52 round 12: NpcTalk: a leaving player clears hold, user and return talk attributes (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round12(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "server/NpcTalk.luau"), (H.MAP, "Server/NpcTalk.luau")):
            s = H.text(base / rel)
            block = H.section(s, "Players.PlayerRemoving:Connect(function(player)", "Players.PlayerAdded")
            self.assertIn('previous.who:SetAttribute("HG_TalkHold", nil)', block)
            self.assertIn('previous.who:SetAttribute("HG_TalkUserId", nil)', block)
            self.assertIn('previous.who:SetAttribute("HG_TalkReturn", nil)', block)
        self.assertEqual(H.text(H.BETA / "server/NpcTalk.luau"), H.text(H.MAP / "Server/NpcTalk.luau"))


if __name__ == "__main__":
    unittest.main()
