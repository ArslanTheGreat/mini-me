"""Pass 56 round 17: ToolOwn.gripOnEquip guards a non-Instance equipped character (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass56_pin import check_round


class PickaxePass56Round17Test(unittest.TestCase):
    def test_round_17(self) -> None:
        check_round(self, 17)


if __name__ == "__main__":
    unittest.main()
