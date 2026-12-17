"""Pass 3 round 11: tap page bond track and fill get fully rounded caps."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass3Round11(unittest.TestCase):
    def test_bond_bar_rounded_caps(self) -> None:
        body = src()
        self.assertIn('\tlocal bondTrackCorner = Instance.new("UICorner")\n\tbondTrackCorner.CornerRadius = UDim.new(1, 0)\n\tbondTrackCorner.Parent = bondTrack', body)
        self.assertIn('\tlocal bondFillCorner = Instance.new("UICorner")\n\tbondFillCorner.CornerRadius = UDim.new(1, 0)\n\tbondFillCorner.Parent = bondFill', body)
        self.assertIn('local bondTrack = frame(page, "Bond track", UDim2.fromScale(0.09, 0.86), UDim2.fromScale(0.82, 0.022), RARITY_BAR_INK)', body)
        self.assertIn('local bondFill = frame(bondTrack, "Bond fill", UDim2.fromScale(0, 0), UDim2.fromScale(math.clamp(rawBond, 0, 1), 1), rank.colour)', body)
        self.assertLess(body.index("bondTrackCorner.Parent = bondTrack"), body.index("bondFill.ZIndex = 3"))
        self.assertLess(body.index("bondFillCorner.Parent = bondFill"), body.index("local bondLine = text"))
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
