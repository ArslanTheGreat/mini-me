"""Map audit pass 48 round 14: CuttingHouse.cut ignored a failed Glimmer add and still reported the Glimmer (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass48Round14(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            for text in (
                'local gok = Wallet_.add(player, "glimmer"',
                '"cut rollback"',
                'return done(false, "glimmer refused")',
            ):
                self.assertIn(text, s, 'CuttingHouse.luau/' + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'CuttingHouse.luau/' + base.name)
        self.assertEqual((BETA / 'CuttingHouse.luau').read_text(encoding='utf-8'), (MAP / 'CuttingHouse.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
