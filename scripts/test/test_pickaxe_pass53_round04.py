"""Pass 53 round 04: PickaxeClip.sampleR6Keys guards malformed key rows."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round04Test(unittest.TestCase):
    def test_round_04(self) -> None:
        check_round(self, 4)


if __name__ == "__main__":
    unittest.main()
