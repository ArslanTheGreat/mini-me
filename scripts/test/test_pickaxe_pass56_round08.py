"""Pass 56 round 08: PickaxeJuiceClient.showBannerNow guards a non-table CONFIG (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass56_pin import check_round


class PickaxePass56Round08Test(unittest.TestCase):
    def test_round_08(self) -> None:
        check_round(self, 8)


if __name__ == "__main__":
    unittest.main()
