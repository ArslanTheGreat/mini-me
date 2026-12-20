"""contract numbers match CardArt W, H, aspect and max bytes"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round12(self) -> None:
        c = cardart_constants()
        self.assertEqual((c.get("W"), c.get("H"), c.get("ART_MAX_BYTES")), (132, 200, 512 * 1024))
        g = math.gcd(c["W"], c["H"])
        aspect = f"{c['W'] // g}:{c['H'] // g} ({c['W'] / c['H']:.2f})"
        self.assertEqual(aspect, "33:50 (0.66)")
        kb = c["ART_MAX_BYTES"] // 1024
        self.assertEqual(kb, 512)
        doc = contract_text(self)
        self.assertIn("- Ideal size and aspect: 132 x 200 pixels, portrait, 33:50 (0.66).", doc)
        self.assertIn("- Largest file: 512 KB.", doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
