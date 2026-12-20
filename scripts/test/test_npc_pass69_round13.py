"""NPC pass 69 round 13: NpcTalk old tests carry UserId and stepped clock mocks."""

import unittest
from npc_pass63_helpers import read

FILES = ["test_npc_pass23_round10.py", "test_npc_pass4_round16.py", "test_npc_pass7_round11.py", "test_npc_pass7_round13.py", "test_npc_pass8_round08.py", "test_npc_pass8_round09.py"]


class NpcPass69Round13(unittest.TestCase):
    def test_npctalk_mocks(self):
        for name in FILES:
            src = read("scripts/test/" + name)
            self.assertIn("UserId = 101", src, name)
        for name in ("test_npc_pass23_round10.py", "test_npc_pass4_round16.py", "test_npc_pass7_round11.py", "test_npc_pass7_round13.py"):
            self.assertIn("NOW = 11", read("scripts/test/" + name), name)


if __name__ == "__main__":
    unittest.main()
