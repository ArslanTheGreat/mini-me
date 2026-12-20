import unittest
from npc_pass60_helpers import talkbox


class NpcPass60Round13(unittest.TestCase):
    def test_prompt_range_signature_and_old_margin_pin(self):
        src = talkbox()
        self.assertIn("-- Pass 60 target 3: enter at the radius edge and keep a small edge band so it cannot flicker.", src)
        for needle in [
            "local function promptInRange(prompt): boolean",
            "local maxDist = prompt.MaxActivationDistance",
            "local d = (pos - root.Position).Magnitude",
            "return d == d and d <= maxDist + PROMPT_RANGE_MARGIN",
            "return ok and inRange == true",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
