"""Map audit pass 46 round 03: RusticFinish roof posts stood 0.3 outside deck edge (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round03(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticFinish.luau').read_text(encoding='utf-8')
            for text in ('d.Position.X + c[1] * (d.Size.X / 2 - 0.4)', 'd.Position.Z + c[2] * (d.Size.Z / 2 - 0.4)'):
                self.assertIn(text, s, 'RusticFinish.luau/' + base.name)
            for text in ('c[1] * (w / 2 - 0.4)', 'c[2] * (dp / 2 - 0.4)'):
                self.assertNotIn(text, s, 'RusticFinish.luau/' + base.name)
        self.assertEqual((BETA / 'RusticFinish.luau').read_text(encoding='utf-8'), (MAP / 'RusticFinish.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
