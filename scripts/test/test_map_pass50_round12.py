"""Map audit pass 50 round 12: The carved sign mark repeated the tilted board CFrame, so a tilt change could slide it off the board. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round12(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Clutter.luau').read_text(encoding='utf-8')
            for text in (
                'local boardCF = cf * CFrame.new(0, 2.6, 0.1) * CFrame.Angles(0, math.rad(-12), math.rad(3))',
                'local signBoard = bx("Sign board", boardCF',
            ):
                self.assertIn(text, s, 'Clutter.luau' + "/" + base.name)
            for text in (
                'cf * CFrame.new(0, 2.6, 0.1) * CFrame.Angles(0, math.rad(-12), math.rad(3)) * CFrame.new',
            ):
                self.assertNotIn(text, s, 'Clutter.luau' + "/" + base.name)
        self.assertEqual((BETA / 'Clutter.luau').read_text(encoding='utf-8'), (MAP / 'Clutter.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
