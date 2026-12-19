"""Map audit pass 46 round 02: RusticLook stair flights had a rail on one side only (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round02(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticLook.luau').read_text(encoding='utf-8')
            for text in ('Stair guard', 'for _, side in ipairs({ -3.2, 3.2 }) do', 'CFrame.new(side, 4, 0)'):
                self.assertIn(text, s, 'RusticLook.luau/' + base.name)
            for text in ():
                self.assertNotIn(text, s, 'RusticLook.luau/' + base.name)
        self.assertEqual((BETA / 'RusticLook.luau').read_text(encoding='utf-8'), (MAP / 'RusticLook.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
