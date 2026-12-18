"""Pass 53 round 08: PickaxeTiers module load guards a non-string borrow key."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round08Test(unittest.TestCase):
    def test_round_08(self) -> None:
        check_round(self, 8)


if __name__ == "__main__":
    unittest.main()
