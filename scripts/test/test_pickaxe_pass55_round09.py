"""Pass 55 round 09: ToolUse.start guards a non-Instance remote child (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round09Test(unittest.TestCase):
    def test_round_09(self) -> None:
        check_round(self, 9)


if __name__ == "__main__":
    unittest.main()
