"""Pass 6 round 18: card fit keeps scale 1 when a slot axis is infinite."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass6Round18(unittest.TestCase):
    def test_fit_infinity_guard(self) -> None:
        body = src()
        block = body[body.index("local function fit()"):body.index("\tfit()\n")]
        pinned = "\t\tif slot.X < 1 or slot.Y < 1 then\n\t\t\tscale.Scale = 1\n\t\t\treturn\n\t\tend"
        clean = "\t\tif slot.X == math.huge or slot.Y == math.huge then\n\t\t\tscale.Scale = 1\n\t\t\treturn\n\t\tend"
        self.assertIn(pinned, block)
        self.assertIn(pinned + "\n" + clean, block)
        self.assertLess(block.index(clean), block.index("scale.Scale = math.max(1"))
        self.assertEqual(block.count("slot.X == math.huge"), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
