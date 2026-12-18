"""Pass 54 round 08: ToolOwn.start guards a non-Instance ToolRemotes child (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round08Test(unittest.TestCase):
    def test_round_08(self) -> None:
        check_round(self, 8)


if __name__ == "__main__":
    unittest.main()
