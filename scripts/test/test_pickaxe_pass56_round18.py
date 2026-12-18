"""Pass 56 round 18: ToolOwn.gripOnEquip guards a non-Instance unequipped character (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass56_pin import check_round


class PickaxePass56Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        check_round(self, 18)


if __name__ == "__main__":
    unittest.main()
