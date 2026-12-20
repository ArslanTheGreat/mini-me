import unittest
from npc_pass61_helpers import npctalk, people


class NpcPass61Round19(unittest.TestCase):
    def test_walker_hold_and_range_close_fit_people_walk_loop(self):
        talk = npctalk()
        walk = people()
        self.assertIn("PublishHolds(model)" if False else "publishHolds(model)", talk)
        self.assertIn("list[player] = now + NpcTalk.HOLD_SECONDS", talk)
        self.assertIn("model:SetAttribute(\"HG_TalkHold\", maxExpiry)", talk)
        self.assertIn("model:SetAttribute(\"HG_TalkHold\", nil)", talk)
        self.assertIn("return entry.model:GetAttribute(\"HG_TalkHold\")", walk)
        self.assertIn("held = finite(hold) and hold > os.clock()", walk)
        self.assertIn("entry.talkFace = held", walk)


if __name__ == "__main__":
    unittest.main()
