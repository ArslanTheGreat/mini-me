"""Pass 54 round 03: PickaxeTiers module load guards malformed ladder prices (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass54_pin import check_round


class PickaxePass54Round03Test(unittest.TestCase):
    def test_round_03(self) -> None:
        check_round(self, 3)


if __name__ == "__main__":
    unittest.main()
