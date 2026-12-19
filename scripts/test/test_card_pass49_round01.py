"""Pass 49 round 01: the card line size is raised to a phone-readable 14 px floor."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass49_pin import ART, MAP_ART, read, mirror, line_size


class T(unittest.TestCase):
    def test_readable_line_size_floor(self) -> None:
        src = read(ART)
        mirror(self, ART, MAP_ART)
        self.assertEqual(line_size(src), 14)
        self.assertIn("CardArt.LINE_SIZE = 14", src)
        self.assertIn("CardArt.NAME_MIN = 13", src)


if __name__ == "__main__":
    unittest.main(verbosity=2)
