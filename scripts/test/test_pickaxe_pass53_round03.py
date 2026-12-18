"""Pass 53 round 03: PickaxeClip.describePattern guards malformed summary fields."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round03Test(unittest.TestCase):
    def test_round_03(self) -> None:
        check_round(self, 3)


if __name__ == "__main__":
    unittest.main()
