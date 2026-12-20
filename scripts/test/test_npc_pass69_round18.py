"""NPC pass 69 round 18: Groups and counts are 51 total: 44 People + 6 NpcTalk + 1 TalkBox."""

import unittest
from npc_pass63_helpers import ROOT
from npc_pass69_helpers import DIFF_51, PEOPLE_44, NPCTALK_6, TALKBOX_1


class NpcPass69Round18(unittest.TestCase):
    def test_groups_and_counts(self):
        self.assertEqual(len(DIFF_51), 51)
        self.assertEqual(len(PEOPLE_44), 44)
        self.assertEqual(len(NPCTALK_6), 6)
        self.assertEqual(len(TALKBOX_1), 1)
        doc = ROOT / "docs" / "NPC-AUDIT-PASS69.md"
        self.assertTrue(doc.is_file())
        text = doc.read_text(encoding="utf-8")
        for needle in ("44", "6", "1", "51", "mock too thin", "NPC code"):
            self.assertIn(needle, text)


if __name__ == "__main__":
    unittest.main()
