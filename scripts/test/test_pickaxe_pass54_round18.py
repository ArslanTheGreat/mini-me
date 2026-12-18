"""Pass 54 round 18: PickaxeJuiceClient guards non-Instance impact and pop children (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round18Test(unittest.TestCase):
    def test_round_18(self) -> None:
        check_round(self, 18)


if __name__ == "__main__":
    unittest.main()
