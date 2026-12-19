"""Pass 48 round 09: the companion signature still watches live fields and its draw uses the roster fallback."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass48_pin import COMP, MAP_COMP, read, mirror


class T(unittest.TestCase):
    def test_companion_sig_and_fallback(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        self.assertIn('local sig = tostring(girl.met) .. "|" .. tostring(girl.bond or 0)', src)
        self.assertIn('.. "|" .. tostring(girl.revealed or false)', src)
        self.assertIn("CardArt.draw(holder, CardArt.liveRow(girl, CardArt.byId[girl.id]), { met = girl.met, bond = CardArt.bondFraction(girl.bond), count = girl.level })", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
