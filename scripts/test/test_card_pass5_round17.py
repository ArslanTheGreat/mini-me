"""Pass 5 round 17: the card fit scale ignores NaN slot sizes instead of writing a NaN UIScale."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass5Round17(unittest.TestCase):
    def test_fit_nan_guard(self) -> None:
        body = src()
        block = body[body.index("local function fit()"):body.index("\tfit()\n")]
        pinned = "\t\tif slot.X < 1 or slot.Y < 1 then\n\t\t\tscale.Scale = 1\n\t\t\treturn\n\t\tend"
        nan_guard = "\t\tif slot.X ~= slot.X or slot.Y ~= slot.Y then\n\t\t\tscale.Scale = 1\n\t\t\treturn\n\t\tend"
        self.assertIn(pinned, block)
        self.assertIn(nan_guard, block)
        self.assertLess(block.index(nan_guard), block.index(pinned))
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
