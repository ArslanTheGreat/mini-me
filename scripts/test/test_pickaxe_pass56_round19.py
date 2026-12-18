"""Pass 56 round 19: ToolInput.showSpyglass guards a malformed stored FOV on a camera swap (TEST ONLY)."""
from __future__ import annotations
import unittest
from scripts.test.pickaxe_pass56_pin import check_round


class PickaxePass56Round19Test(unittest.TestCase):
    def test_round_19(self) -> None:
        check_round(self, 19)


if __name__ == "__main__":
    unittest.main()
