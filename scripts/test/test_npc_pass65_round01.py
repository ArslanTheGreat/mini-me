import unittest
from npc_pass65_helpers import talkbox


class NpcPass65Round01(unittest.TestCase):
    def test_live_travel_line_helper_reads_drawn_rect_only(self):
        src = talkbox()
        for needle in [
            "-- Pass 65 target 1: read the live travel wait line rect so the talk box never sits on it.",
            "local function liveTravelLine()",
            'local lineGui = ph and ph:FindFirstChild("HG_TravelLine")',
            'if not lineGui or not lineGui:IsA("ScreenGui") or lineGui.Enabled == false then return nil end',
            'local label = lineGui:FindFirstChildWhichIsA("TextLabel", true)',
            "local pos = label.AbsolutePosition local size = label.AbsoluteSize",
            "return { x = x, y = y, w = w, h = h }",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
