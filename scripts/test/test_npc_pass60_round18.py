import re
import unittest
from npc_pass60_helpers import npctalk, read, usable


class NpcPass60Round18(unittest.TestCase):
    def test_abyss_region_npcs_all_have_authored_lines(self):
        self.assertIn("Pass 60 target 4", npctalk())
        src = read("projects/hidden-gems/src/shared/Abyss.luau")
        blocks = re.findall(r"lines = \{([^}]*)\}", src)
        self.assertGreaterEqual(len(blocks), 8)
        for block in blocks:
            lines = re.findall(r'"([^"]*)"', block)
            self.assertGreaterEqual(len(lines), 3)
            self.assertTrue(all(usable(line) for line in lines), lines)


if __name__ == "__main__":
    unittest.main()
