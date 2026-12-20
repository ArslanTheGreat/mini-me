import unittest
from npc_pass60_helpers import npctalk


class NpcPass60Round15(unittest.TestCase):
    def test_click_speak_route_sanitizes_lines(self):
        src = npctalk()
        self.assertIn("if not okLines or type(lines) ~= \"table\" then lines = NpcTalk.DEFAULT end -- Pass 60 target 4: filter empty and placeholder lines on the click route too. lines = sanitizeTalkLines(lines)", src)
        self.assertLess(src.index("local function clickSpeak"), src.index("lines = sanitizeTalkLines(lines)"))


if __name__ == "__main__":
    unittest.main()
