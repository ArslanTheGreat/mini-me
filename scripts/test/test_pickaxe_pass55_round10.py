"""Pass 55 round 10: ToolOwn.retiredFolder guards a non-Instance folder child (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round10Test(unittest.TestCase):
    def test_round_10(self) -> None:
        check_round(self, 10)


if __name__ == "__main__":
    unittest.main()
