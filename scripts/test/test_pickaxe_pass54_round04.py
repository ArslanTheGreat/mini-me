"""Pass 54 round 04: ToolUse.start guards a missing PlayerRemoving signal (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round04Test(unittest.TestCase):
    def test_round_04(self) -> None:
        check_round(self, 4)


if __name__ == "__main__":
    unittest.main()
