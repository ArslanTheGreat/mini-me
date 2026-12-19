"""Pass 55 round 06: tove ground slab clears portalpillar."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import ground_hits


class T(unittest.TestCase):
    def test_tove_ground_slab_clears_portalpillar(self) -> None:
        src = read(SERVER)
        sp = next(s for s in GROUND if s['id'] == 'tove')
        self.assertEqual(ground_hits(src, sp), (), 'Tove find ground overlaps PortalPillar')


if __name__ == "__main__":
    unittest.main(verbosity=2)
