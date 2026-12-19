"""Map audit pass 53 round 20: The Hoverboard remote had no rate limit, so repeated Toggle calls could spam board creation and destruction. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round20(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Hoverboard.luau').read_text(encoding='utf-8')
            self.assertIn('if boardAt[player] and now - boardAt[player] < 0.25 then', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('boardAt[player] = now', s, "Hoverboard.luau" + "/" + base.name)
        self.assertEqual((BETA / 'Hoverboard.luau').read_text(encoding='utf-8'), (MAP / 'Hoverboard.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
