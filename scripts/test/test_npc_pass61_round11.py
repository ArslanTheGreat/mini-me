import unittest
from npc_pass61_helpers import npctalk


class NpcPass61Round11(unittest.TestCase):
    def test_recent_close_guard_helpers_exist(self):
        src = npctalk()
        for needle in [
            "-- Pass 61 target 3: ignore a leftover second event from the same press that closed a talk.",
            "local lastClose = {}",
            "local function samePressClose(player, model, now): boolean",
            "local function markPressClose(player, model, now)",
            "now - at >= 0 and now - at < NpcTalk.DOUBLE_EVENT",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
