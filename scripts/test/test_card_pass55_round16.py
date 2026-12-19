"""Pass 55 round 16: truth step trimmed and clears pillar."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import truth_step_size, truth_step_cf, box_solid_hits


class T(unittest.TestCase):
    def test_truth_step_trimmed_and_clears_pillar(self) -> None:
        src = read(SERVER)
        s = read(TRUTH)
        size = truth_step_size(s)
        self.assertAlmostEqual(size[0], 2.8, places=2)
        half = size[0] / 2
        top = truth_step_cf(s) + size[1] / 2
        for sid in ('pippa', 'tove'):
            sp = next(x for x in GROUND if x['id'] == sid)
            self.assertEqual(box_solid_hits(sp['x'], sp['z'], half, sp['y'] - 0.05, top), (), sid + ' Truth step overlaps PortalPillar')


if __name__ == "__main__":
    unittest.main(verbosity=2)
