"""Map audit pass 48 round 19: Two Wellmouth door prompts within 12 studs overlapped and showed at the arrival point (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass48Round19(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'TravelDoors.luau').read_text(encoding='utf-8')
            for text in (
                'Pass 48: the two Wellmouth doors stand 14 studs apart',
                'distance = 6,',
            ):
                self.assertIn(text, s, 'TravelDoors.luau/' + base.name)
            for text in (
                'distance = 12,',
            ):
                self.assertNotIn(text, s, 'TravelDoors.luau/' + base.name)
        self.assertEqual((BETA / 'TravelDoors.luau').read_text(encoding='utf-8'), (MAP / 'TravelDoors.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
