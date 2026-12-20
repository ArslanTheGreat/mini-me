import re
import unittest
from npc_pass60_helpers import PAIRS, npctalk, read, usable


class NpcPass60Round17(unittest.TestCase):
    def test_town_folk_every_npc_has_authored_lines(self):
        self.assertIn("Pass 60 target 4", npctalk())
        src = read(PAIRS["TownFolk.luau"][0])
        blocks = re.findall(r"lines = \{([^}]*)\}", src)
        self.assertEqual(len(blocks), 9)
        for block in blocks:
            lines = re.findall(r'"([^"]*)"', block)
            self.assertEqual(len(lines), 3)
            self.assertTrue(all(usable(line) for line in lines), lines)


if __name__ == "__main__":
    unittest.main()
