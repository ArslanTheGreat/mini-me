"""CardArt has ART_MAX_BYTES and BETA/map copies are byte-identical"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round11(self) -> None:
        beta = cardart_constants(CARDART)
        mapp = cardart_constants(CARDART_MAP)
        self.assertEqual(beta.get("W"), 132)
        self.assertEqual(beta.get("H"), 200)
        self.assertEqual(beta.get("ART_MAX_BYTES"), 512 * 1024)
        self.assertEqual(beta, mapp)
        self.assertEqual(CARDART.read_bytes(), CARDART_MAP.read_bytes())
        self.assertIn("CardArt.ART_MAX_BYTES = 512 * 1024", read(CARDART))


if __name__ == "__main__":
    unittest.main(verbosity=2)
