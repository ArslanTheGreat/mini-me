"""Pass 53 round 12: Tools.lookColor guards non-finite colour channels."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round12Test(unittest.TestCase):
    def test_round_12(self) -> None:
        check_round(self, 12)


if __name__ == "__main__":
    unittest.main()
