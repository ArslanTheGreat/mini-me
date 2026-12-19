"""Map audit pass 46 round 01: RusticLook terrace and landing deck Z edges had no guard (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round01(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticLook.luau').read_text(encoding='utf-8')
            for text in ('Deck edge guard', '{ zPlus = 8 }', '{ zMinus = 6, zPlus = 7 }', 'edgeGuard(-1, gaps.zMinus)'):
                self.assertIn(text, s, 'RusticLook.luau/' + base.name)
            for text in ():
                self.assertNotIn(text, s, 'RusticLook.luau/' + base.name)
        self.assertEqual((BETA / 'RusticLook.luau').read_text(encoding='utf-8'), (MAP / 'RusticLook.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
