"""Pass 56 round 20: ToolUse bandage job guards a non-Instance Humanoid child (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass56_pin import check_round


class PickaxePass56Round20Test(unittest.TestCase):
    def test_round_20(self) -> None:
        check_round(self, 20)


if __name__ == "__main__":
    unittest.main()
