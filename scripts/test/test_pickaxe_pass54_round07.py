"""Pass 54 round 07: ToolInput.useTool guards a non-Instance HG_ToolUse child (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round07Test(unittest.TestCase):
    def test_round_07(self) -> None:
        check_round(self, 7)


if __name__ == "__main__":
    unittest.main()
