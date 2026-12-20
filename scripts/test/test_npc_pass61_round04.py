import unittest
from npc_pass61_helpers import talkbox


class NpcPass61Round04(unittest.TestCase):
    def test_prompt_in_range_uses_stored_base_and_keeps_pass60_pins(self):
        src = talkbox()
        for needle in [
            "local storedBase = prompt.__talkEdgeBase if type(storedBase) == \"number\" and storedBase == storedBase and storedBase > 0 and math.abs(storedBase) ~= math.huge then maxDist = storedBase end",
            "local wasInside = prompt.__talkRangeInside == true",
            "if d == d and d <= maxDist then prompt.__talkRangeInside = true return true end",
            "if wasInside then return d == d and d <= maxDist + PROMPT_RANGE_MARGIN end",
            "prompt.__talkRangeInside = false return false",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
