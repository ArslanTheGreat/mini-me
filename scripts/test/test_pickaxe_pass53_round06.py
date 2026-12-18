"""Pass 53 round 06: PickaxeJuice.profile guards a malformed chosen profile."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round06Test(unittest.TestCase):
    def test_round_06(self) -> None:
        check_round(self, 6)


if __name__ == "__main__":
    unittest.main()
