"""Map audit pass 46 round 05: RusticFinish plank end was a collidable lip on bridge lane (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round05(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticFinish.luau').read_text(encoding='utf-8')
            for text in ('Vector3.new(d.Size.X * 0.55, 0.18, 0.7), P.timberDark, M.Wood, false)',):
                self.assertIn(text, s, 'RusticFinish.luau/' + base.name)
            for text in ():
                self.assertNotIn(text, s, 'RusticFinish.luau/' + base.name)
        self.assertEqual((BETA / 'RusticFinish.luau').read_text(encoding='utf-8'), (MAP / 'RusticFinish.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
