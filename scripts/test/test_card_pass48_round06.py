"""Pass 48 round 06: the floating companion card merges the full roster row into its live draw."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_companion_uses_roster_fallback(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn(
            "CardArt.draw(holder, CardArt.liveRow(girl, CardArt.byId[girl.id]), { met = girl.met, bond = CardArt.bondFraction(girl.bond), count = girl.level })",
            src,
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
