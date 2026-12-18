"""Pass 56 round 04: PickaxeJuiceClient.clearLook guards a malformed ring list and slot (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass56_pin import check_round


class PickaxePass56Round04Test(unittest.TestCase):
    def test_round_04(self) -> None:
        check_round(self, 4)


if __name__ == "__main__":
    unittest.main()
