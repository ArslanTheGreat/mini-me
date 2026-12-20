import unittest
from npc_pass60_helpers import npctalk


class NpcPass60Round16(unittest.TestCase):
    def test_prompt_trigger_route_sanitizes_lines(self):
        src = npctalk()
        self.assertIn("if #lines == 0 then lines = NpcTalk.DEFAULT end -- Pass 60 target 4: filter empty and placeholder lines before the prompt opens. lines = sanitizeTalkLines(lines)", src)
        self.assertLess(src.index("lines = sanitizeTalkLines(lines)"), src.index("PromptTriggered") if "PromptTriggered" in src else len(src) + 1)


if __name__ == "__main__":
    unittest.main()
