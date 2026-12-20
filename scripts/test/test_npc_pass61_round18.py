import unittest
from npc_pass61_helpers import npctalk


class NpcPass61Round18(unittest.TestCase):
    def test_range_watcher_wired_once_inside_start(self):
        src = npctalk()
        for needle in [
            "local rangeWired = false",
            "local rangeLink = nil",
            "-- Pass 61 target 4: start one heartbeat range watcher for speaker hold and out-of-range close.",
            "if not rangeWired then local okService, runService = pcall(function() return game:GetService(\"RunService\") end)",
            "return runService.Heartbeat:Connect(function() pcall(refreshTalkRanges) end)",
            "rangeWired = true rangeLink = link",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
