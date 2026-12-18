"""Pass 54 round 06: ToolInput.ready guards a malformed stored use clock (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round06Test(unittest.TestCase):
    def test_round_06(self) -> None:
        check_round(self, 6)


if __name__ == "__main__":
    unittest.main()
