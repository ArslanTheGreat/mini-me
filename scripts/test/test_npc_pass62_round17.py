import unittest
from npc_pass62_helpers import npctalk


class NpcPass62Round17(unittest.TestCase):
    def test_replaced_model_relink_watcher_wired(self):
        src = npctalk()
        for needle in [
            "-- Pass 62 target 4: a newly added or respawned NPC model is wired talkable straight away.",
            "local relinkWired = false",
            "local relinkLink = nil",
            "local relinkQueued = false",
            "local function queueRelink()",
            "if item ~= nil and item:IsA(\"Model\") and (isPerson(item) or isCastNpc(item)) then queueRelink()",
            "workspace.DescendantAdded:Connect(function(item)",
            "if not relinkWired then",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
