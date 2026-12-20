"""all 43 contract rows match CardArt constants for size, aspect and max"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round13(self) -> None:
        c = cardart_constants()
        self.assertEqual((c.get("W"), c.get("H"), c.get("ART_MAX_BYTES")), (132, 200, 512 * 1024))
        g = math.gcd(c["W"], c["H"])
        size = f"{c['W']} x {c['H']} px"
        aspect = f"{c['W'] // g}:{c['H'] // g} ({c['W'] / c['H']:.2f})"
        kb = f"{c['ART_MAX_BYTES'] // 1024} KB"
        rows = contract_rows(contract_text(self))
        for girl in roster_ids():
            parts = rows[girl]
            self.assertEqual(parts[4], size, girl)
            self.assertEqual(parts[5], aspect, girl)
            self.assertEqual(parts[6], kb, girl)


if __name__ == "__main__":
    unittest.main(verbosity=2)
