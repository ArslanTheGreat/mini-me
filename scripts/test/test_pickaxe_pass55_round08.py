"""Pass 55 round 08: ToolUse.start guards a non-Instance folder child (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round08Test(unittest.TestCase):
    def test_round_08(self) -> None:
        check_round(self, 8)


if __name__ == "__main__":
    unittest.main()
