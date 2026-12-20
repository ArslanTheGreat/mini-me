import re
import unittest
from npc_pass60_helpers import npctalk, read, usable


class NpcPass60Round19(unittest.TestCase):
    def test_wayfarers_all_have_dialogue_nodes(self):
        self.assertIn("Pass 60 target 4", npctalk())
        src = read("projects/hidden-gems/src/shared/Wayfarers.luau")
        self.assertEqual(len(re.findall(r'^\tid = "(orin|nia|vael)",', src, re.M)), 3)
        texts = re.findall(r'\btext = "([^"]*)"', src)
        self.assertGreaterEqual(len(texts), 21)
        self.assertTrue(all(usable(text) for text in texts))
        self.assertEqual(src.count('root = "intro"'), 3)


if __name__ == "__main__":
    unittest.main()
