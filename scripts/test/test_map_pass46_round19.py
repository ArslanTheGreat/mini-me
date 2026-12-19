"""Map audit pass 46 round 19: TravelDoors spill disc stayed at door ground on a stepped approach (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round19(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'TravelDoors.luau').read_text(encoding='utf-8')
            for text in ('local approachGround = groundAt(frontAt.X, frontAt.Z, ground)', 'local spillLift = math.clamp(approachGround - ground, -0.5, 0.5) + 0.06'):
                self.assertIn(text, s, 'TravelDoors.luau/' + base.name)
            for text in ():
                self.assertNotIn(text, s, 'TravelDoors.luau/' + base.name)
        self.assertEqual((BETA / 'TravelDoors.luau').read_text(encoding='utf-8'), (MAP / 'TravelDoors.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
