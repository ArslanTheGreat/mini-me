"""Pass 55 round 13: ToolInput.showSpyglass guards a non-Camera restore camera (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass55_pin import check_round


class PickaxePass55Round13Test(unittest.TestCase):
    def test_round_13(self) -> None:
        check_round(self, 13)


if __name__ == "__main__":
    unittest.main()
