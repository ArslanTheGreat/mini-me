"""Map audit pass 52 round 18: BlockyBody warned in Output when an R6 swap failed instead of failing quietly. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round18(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'BlockyBody.luau').read_text(encoding='utf-8')
            for text in (
                '-- Pass 52: a failed R6 swap is skipped quietly',
            ):
                self.assertIn(text, s, 'BlockyBody.luau' + "/" + base.name)
            for text in (
                'warn(',
            ):
                self.assertNotIn(text, s, 'BlockyBody.luau' + "/" + base.name)
        self.assertEqual((BETA / 'BlockyBody.luau').read_text(encoding='utf-8'), (MAP / 'BlockyBody.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
