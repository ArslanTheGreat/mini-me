"""Pass 54 round 09: ToolOwn.handPickaxe guards a non-Instance character (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round09Test(unittest.TestCase):
    def test_round_09(self) -> None:
        check_round(self, 9)


if __name__ == "__main__":
    unittest.main()
