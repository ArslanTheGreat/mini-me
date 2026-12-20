"""Pass 77 round 11: both CardArt copies share the artFileExists hook and keep the path guard."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_has_picture_file_hook_and_pair(self) -> None:
        beta = read(CARDART)
        self.assertEqual(CARDART.read_bytes(), MAP_ART.read_bytes(), "BETA and map CardArt must stay identical")
        self.assertIn("CardArt.artFileExists = nil", beta)
        block = beta[beta.index("function CardArt.hasPicture(g)"):beta.index("-- true when her painted card")]
        for token in ("CardArt.artId(g) ~= 0", "CardArt.artAssetPathFor", '== ""',
                      'type(CardArt.artFileExists) == "function"', "pcall(CardArt.artFileExists, path)",
                      "not present"):
            self.assertIn(token, block, token)

if __name__ == "__main__":
    unittest.main(verbosity=2)
