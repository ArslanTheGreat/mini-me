import unittest
from npc_pass65_helpers import npctalk, talkbox


class NpcPass65Round19(unittest.TestCase):
    def test_gate_held_prompt_waits_out_of_range_and_server_closes_talk_clean(self):
        src = talkbox()
        for needle in [
            "-- Pass 65 target 4: the NPC went away; keep the prompt held until it comes back.",
            "elseif okAlive and alive then",
            "heldTalkPrompts[prompt] = true",
        ]:
            self.assertIn(needle, src)
        server = npctalk()
        for needle in [
            "local function closeRangeTalk(player, previous)",
            "releaseHold(player, model)",
            "remote:FireClient(player, \"\", {})",
            "last[player] = nil lastClose[player] = nil",
            "HG_TalkRangeClosed",
            "NpcTalk.REACH + NpcTalk.RANGE_MARGIN",
        ]:
            self.assertIn(needle, server)


if __name__ == "__main__":
    unittest.main()
