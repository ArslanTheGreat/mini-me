import unittest
from npc_pass61_helpers import npctalk


class NpcPass61Round17(unittest.TestCase):
    def test_refresh_ranges_holds_in_range_and_closes_clean_out_of_range(self):
        src = npctalk()
        for needle in [
            "local function closeRangeTalk(player, previous)",
            "local function refreshTalkRanges()",
            "if d <= NpcTalk.REACH then local list = talkHolds[model] if type(list) == \"table\" and list[player] ~= nil then list[player] = now + NpcTalk.HOLD_SECONDS",
            "elseif d > NpcTalk.REACH + NpcTalk.RANGE_MARGIN then table.insert(outOfRange, { player = player, previous = previous })",
            "releaseHold(player, model)",
            "remote:FireClient(player, \"\", {})",
            "last[player] = nil lastClose[player] = nil",
            "workspace:SetAttribute(\"HG_TalkRangeClosed\", safeCount(workspace:GetAttribute(\"HG_TalkRangeClosed\")) + 1)",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
