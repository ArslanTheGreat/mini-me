"""Map audit pass 52 round 14: CuttingHouse guidance hook waited for the Guidance sibling with no timeout, so a missing sibling hung the hook. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round14(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            for text in (
                'require(script.Parent:WaitForChild("Guidance", 5))',
            ):
                self.assertIn(text, s, 'CuttingHouse.luau' + "/" + base.name)
            for text in (
                'WaitForChild("Guidance")',
            ):
                self.assertNotIn(text, s, 'CuttingHouse.luau' + "/" + base.name)
        self.assertEqual((BETA / 'CuttingHouse.luau').read_text(encoding='utf-8'), (MAP / 'CuttingHouse.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
