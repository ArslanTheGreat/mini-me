"""Map audit pass 48 round 10: Cutting bench prompt ignored line of sight through the board and from behind (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass48Round10(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            for text in (
                'Pass 48: no line-of-sight test let the bench prompt show through the board',
                'prompt.RequiresLineOfSight = true',
            ):
                self.assertIn(text, s, 'CuttingHouse.luau/' + base.name)
            for text in (
                'prompt.RequiresLineOfSight = false',
            ):
                self.assertNotIn(text, s, 'CuttingHouse.luau/' + base.name)
        self.assertEqual((BETA / 'CuttingHouse.luau').read_text(encoding='utf-8'), (MAP / 'CuttingHouse.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
