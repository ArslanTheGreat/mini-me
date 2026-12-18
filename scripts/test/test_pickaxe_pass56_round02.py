"""Pass 56 round 02: PickaxeJuiceClient.clearLook guards a malformed star list, slot and tween/part lists (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass56_pin import check_round


class PickaxePass56Round02Test(unittest.TestCase):
    def test_round_02(self) -> None:
        check_round(self, 2)


if __name__ == "__main__":
    unittest.main()
