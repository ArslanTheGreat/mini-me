"""NPC pass 69 round 19: Doc has two plain trust lines for Arslan and lane status repeats them."""

import unittest
from npc_pass63_helpers import ROOT


class NpcPass69Round19(unittest.TestCase):
    def test_doc_and_lane_status_trust_real_luau(self):
        doc = ROOT / "docs" / "NPC-AUDIT-PASS69.md"
        self.assertTrue(doc.is_file())
        text = doc.read_text(encoding="utf-8")
        self.assertIn("## Trusted setup in two plain lines for Arslan", text)
        lines = [line.strip() for line in text.split("## Trusted setup in two plain lines for Arslan", 1)[1].strip().splitlines() if line.strip()][:2]
        self.assertIn("real Luau on PATH", lines[0])
        self.assertIn("without luau", lines[1].lower())
        lane = (ROOT / "docs" / "CURRENT-STATE.md").read_text(encoding="utf-8")
        self.assertIn("Trust the setup with real Luau on PATH", lane)
        self.assertIn("Without Luau", lane)


if __name__ == "__main__":
    unittest.main()
