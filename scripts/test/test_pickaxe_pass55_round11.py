"""Pass 55 round 11: ToolOwn.templateKind guards non-Instance template children (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round11Test(unittest.TestCase):
    def test_round_11(self) -> None:
        check_round(self, 11)


if __name__ == "__main__":
    unittest.main()
