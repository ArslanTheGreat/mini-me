"""Pass 54 round 05: ToolUse.onUse guards a non-function job entry (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round05Test(unittest.TestCase):
    def test_round_05(self) -> None:
        check_round(self, 5)


if __name__ == "__main__":
    unittest.main()
