"""Map audit pass 50 round 13: The carved sign mark back sat 0.005 inside the board face and could z-fight. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round13(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Clutter.luau').read_text(encoding='utf-8')
            for text in (
                'bx("Sign mark", boardCF * CFrame.new(0, 0, 0.095)',
            ):
                self.assertIn(text, s, 'Clutter.luau' + "/" + base.name)
            for text in (
                '* CFrame.new(0, 0, 0.09)',
            ):
                self.assertNotIn(text, s, 'Clutter.luau' + "/" + base.name)
        self.assertEqual((BETA / 'Clutter.luau').read_text(encoding='utf-8'), (MAP / 'Clutter.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
