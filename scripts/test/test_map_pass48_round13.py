"""Map audit pass 48 round 13: CuttingHouse.cut allowed two overlapping cut flows for one player (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass48Round13(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            for text in (
                'local cutting = {}',
                'if cutting[player] then',
                'return false, "busy"',
                'local function done(ok, line)',
            ):
                self.assertIn(text, s, 'CuttingHouse.luau/' + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'CuttingHouse.luau/' + base.name)
        self.assertEqual((BETA / 'CuttingHouse.luau').read_text(encoding='utf-8'), (MAP / 'CuttingHouse.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
