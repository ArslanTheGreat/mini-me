"""Map audit pass 46 round 04: RusticFinish rail return overhung 0.15 past deck edge (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round04(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticFinish.luau').read_text(encoding='utf-8')
            for text in ('x - sx * 0.45', 'z - sz * 0.45'):
                self.assertIn(text, s, 'RusticFinish.luau/' + base.name)
            for text in ('x - sx * 0.3', 'z - sz * 0.3'):
                self.assertNotIn(text, s, 'RusticFinish.luau/' + base.name)
        self.assertEqual((BETA / 'RusticFinish.luau').read_text(encoding='utf-8'), (MAP / 'RusticFinish.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
