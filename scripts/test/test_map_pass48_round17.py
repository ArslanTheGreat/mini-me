"""Map audit pass 48 round 17: TravelDoors arrival did not hold the door prompt cooldown, so an arrival press could bounce back (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass48Round17(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'TravelDoors.luau').read_text(encoding='utf-8')
            for text in (
                'Pass 48: arrival left angular velocity alive and did not hold the door prompt cooldown',
                'lastTry[player] = os.clock()',
            ):
                self.assertIn(text, s, 'TravelDoors.luau/' + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'TravelDoors.luau/' + base.name)
        self.assertEqual((BETA / 'TravelDoors.luau').read_text(encoding='utf-8'), (MAP / 'TravelDoors.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
