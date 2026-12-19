"""Map audit pass 52 round 06: DayCycle waited for the ZoneLight sibling with no timeout inside its boot pcall, so a missing sibling hung the light start. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round06(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'DayCycle.luau').read_text(encoding='utf-8')
            for text in (
                'WaitForChild("ZoneLight", 5)',
            ):
                self.assertIn(text, s, 'DayCycle.luau' + "/" + base.name)
            for text in (
                'WaitForChild("ZoneLight")',
            ):
                self.assertNotIn(text, s, 'DayCycle.luau' + "/" + base.name)
        self.assertEqual((BETA / 'DayCycle.luau').read_text(encoding='utf-8'), (MAP / 'DayCycle.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
