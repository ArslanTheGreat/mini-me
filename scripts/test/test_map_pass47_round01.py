"""Map audit pass 47 round 01: RusticFinish deck roofs sat 4.8-5.0 studs above the deck and bumped the player head (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass47Round01(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticFinish.luau').read_text(encoding='utf-8')
            for text in (
                'Vector3.new(w * 0.56, 0.26, dp), P.timberDark, M.Wood, false',
            ):
                self.assertIn(text, s, 'RusticFinish.luau/' + base.name)
            for text in (
                'Vector3.new(w * 0.56, 0.26, dp), P.timberDark, M.Wood, true',
            ):
                self.assertNotIn(text, s, 'RusticFinish.luau/' + base.name)
        self.assertEqual((BETA / 'RusticFinish.luau').read_text(encoding='utf-8'), (MAP / 'RusticFinish.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
