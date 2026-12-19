"""Pass 53 round 05: PickaxeClip.sampleR6Keys guards malformed clip constants."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass53_pin import check_round


class PickaxePass53Round05Test(unittest.TestCase):
    def test_round_05(self) -> None:
        check_round(self, 5)


if __name__ == "__main__":
    unittest.main()
