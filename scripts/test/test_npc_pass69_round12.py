"""NPC pass 69 round 12: People helper defines IsDescendantOf and dummy workspace ancestry."""

import unittest
from npc_pass69_helpers import people_mock_text
from npc_pass63_helpers import read


class NpcPass69Round12(unittest.TestCase):
    def test_people_mock_ancestry(self):
        src = people_mock_text()
        self.assertIn("function o:IsDescendantOf(ancestor)", src)
        self.assertIn("WORKSPACE_REF = workspace", src)
        inline = read("scripts/test/test_npc_pass1.py")
        self.assertIn("function o:IsDescendantOf(ancestor)", inline)


if __name__ == "__main__":
    unittest.main()
