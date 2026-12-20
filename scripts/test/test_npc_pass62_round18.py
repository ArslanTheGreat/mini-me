import unittest
from npc_pass62_helpers import npctalk


class NpcPass62Round18(unittest.TestCase):
    def test_relink_closes_old_then_starts_talk_on_new(self):
        src = npctalk()
        for needle in [
            "local function run() relinkQueued = false pcall(closeLostSpeakers) pcall(NpcTalk.start) end",
            "pcall(task.defer, run)",
            "workspace.DescendantRemoving:Connect(function()",
            "remote:FireClient(player, \"\", {})",
            "previous.who:SetAttribute(\"HG_TalkHold\", nil)",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
