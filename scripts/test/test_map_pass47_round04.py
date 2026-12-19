"""Map audit pass 47 round 04: RusticLook stair guards were one low 3.6 side that could be jumped (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass47Round04(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticLook.luau').read_text(encoding='utf-8')
            for text in (
                'for _, side in ipairs({ -3.2, 3.2 }) do',
                'CFrame.new(side, 4, 0), Vector3.new(0.3, 8, math.abs(run) + 0.6)',
            ):
                self.assertIn(text, s, 'RusticLook.luau/' + base.name)
            for text in (
                'CFrame.new(-3.2, 1.8, 0)',
                'Vector3.new(0.3, 3.6, math.abs(run) + 0.6)',
            ):
                self.assertNotIn(text, s, 'RusticLook.luau/' + base.name)
        self.assertEqual((BETA / 'RusticLook.luau').read_text(encoding='utf-8'), (MAP / 'RusticLook.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
