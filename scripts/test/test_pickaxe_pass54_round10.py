"""Pass 54 round 10: ToolOwn.wantedIds guards an infinite BETA_Pick (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round10Test(unittest.TestCase):
    def test_round_10(self) -> None:
        check_round(self, 10)


if __name__ == "__main__":
    unittest.main()
