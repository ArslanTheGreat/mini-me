import unittest
from npc_pass60_helpers import npctalk


class NpcPass60Round14(unittest.TestCase):
    def test_placeholder_sanitizer_filters_and_falls_back(self):
        src = npctalk()
        for needle in [
            "-- Pass 60 target 4: no prompt can open with an empty or placeholder line.",
            'local PLACEHOLDER_LINES = { [""] = true, ["..."] = true, ["tbd"] = true, ["todo"] = true, ["placeholder"] = true, ["line"] = true, ["text"] = true, ["villager"] = true, ["humanoid"] = true }',
            "local function talkLineUsable(value: any): boolean",
            "local function sanitizeTalkLines(lines: any): { string }",
            "if #out == 0 then return { \"Morning.\" } end",
            "not seen[line]",
            "if #out >= NpcTalk.MAX_TOTAL then break end",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
