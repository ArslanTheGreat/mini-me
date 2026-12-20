"""NPC pass 69 round 17: two saved suite logs show the same green result."""

import unittest

from npc_pass63_helpers import ROOT, read
from npc_pass69_helpers import DIFF_51, run_all_51


class NpcPass69Round17(unittest.TestCase):
    def test_two_after_logs_green(self):
        summary = ROOT / "captures" / "npc-audit-pass69" / "after-counts.txt"
        self.assertTrue(summary.is_file(), "after-counts.txt must exist")
        text = read("captures/npc-audit-pass69/after-counts.txt")
        self.assertIn("npc-no-luau-after.log: Ran 1387 tests OK (skipped=186)", text)
        self.assertIn("npc-with-luau-after.log: Ran 1387 tests OK (skipped=12)", text)
        for name in ("captures/npc-audit-pass69/npc-no-luau-after.log", "captures/npc-audit-pass69/npc-with-luau-after.log"):
            self.assertTrue((ROOT / name).is_file(), name)
        result = run_all_51()
        self.assertEqual(result["ran"], len(DIFF_51))
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
