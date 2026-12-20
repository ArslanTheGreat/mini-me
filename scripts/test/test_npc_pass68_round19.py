import unittest
from pathlib import Path
from npc_pass68_helpers import ROOT


class NpcPass68Round19(unittest.TestCase):
    def test_target3_doc_two_plain_cause_lines_for_arslan(self):
        doc = ROOT / "docs" / "NPC-AUDIT-PASS68.md"
        self.assertTrue(doc.is_file(), "docs/NPC-AUDIT-PASS68.md must exist")
        text = doc.read_text(encoding="utf-8")
        self.assertIn("## Cause in two plain lines for Arslan", text)
        section = text.split("## Cause in two plain lines for Arslan", 1)[1].strip().splitlines()
        lines = [line.strip() for line in section if line.strip()][:3]
        self.assertGreaterEqual(len(lines), 2)
        self.assertIn("Pass 66", lines[0])
        self.assertIn("Pass 68", lines[1])
        self.assertIn("nil", (lines[0] + lines[1]).lower())


if __name__ == "__main__":
    unittest.main()
