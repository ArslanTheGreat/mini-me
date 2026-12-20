import unittest
from npc_pass60_helpers import talkbox


class NpcPass60Round08(unittest.TestCase):
    def test_out_of_range_held_press_drops_clean(self):
        src = talkbox()
        self.assertIn("if not prompt or prompt.Parent == nil or prompt.Enabled ~= true or not promptInRange(prompt) then -- Pass 60 target 2: a press that walked out of range drops clean, never fires late. pendingTalkPressAt = 0 return false end pendingTalkPressAt = 0 prompt:InputHoldBegin()", src)
        self.assertNotIn("if not prompt or prompt.Parent == nil or prompt.Enabled ~= true or not promptInRange(prompt) then return false end", src)


if __name__ == "__main__":
    unittest.main()
