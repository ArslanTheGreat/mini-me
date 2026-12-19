"""Pass 56 round 10: model destroying and ancestry hooks call untrack."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass56_helpers as H
class R(unittest.TestCase):
    def test_fix(self):
        for p in H.pair("People"):
            s=H.text(p)
            for needle in (
                'model.Destroying:Connect(function()',
                'model.AncestryChanged:Connect(function(_, parent)',
                'bindModelCleanup(model)',
            ):
                self.assertIn(needle, s, p)
if __name__ == "__main__":
    unittest.main()
