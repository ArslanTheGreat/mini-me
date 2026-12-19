"""Map audit pass 50 round 16: The door name label filled the whole plate and could clip against the edge. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round16(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'TravelDoors.luau').read_text(encoding='utf-8')
            for text in (
                'label.Size = UDim2.fromScale(0.94, 0.82)',
                'label.Position = UDim2.fromScale(0.03, 0.09)',
            ):
                self.assertIn(text, s, 'TravelDoors.luau' + "/" + base.name)
            for text in (
                'label.Size = UDim2.fromScale(1, 1)',
            ):
                self.assertNotIn(text, s, 'TravelDoors.luau' + "/" + base.name)
        self.assertEqual((BETA / 'TravelDoors.luau').read_text(encoding='utf-8'), (MAP / 'TravelDoors.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
