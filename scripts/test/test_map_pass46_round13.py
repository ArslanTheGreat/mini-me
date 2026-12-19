"""Map audit pass 46 round 13: CuttingHouse plinth had no collision so bodies clipped its base (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round13(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            for text in ('plinth.CanCollide = true', 'plinth.CanQuery = true'):
                self.assertIn(text, s, 'CuttingHouse.luau/' + base.name)
            for text in ('plinth.CanCollide = false',):
                self.assertNotIn(text, s, 'CuttingHouse.luau/' + base.name)
        self.assertEqual((BETA / 'CuttingHouse.luau').read_text(encoding='utf-8'), (MAP / 'CuttingHouse.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
