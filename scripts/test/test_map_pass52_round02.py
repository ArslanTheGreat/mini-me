"""Map audit pass 52 round 02: RusticForms waited on Shared/TreeSpots with no timeout inside its boot pcall, so a missing shared folder hung boot instead of falling back. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round02(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticForms.luau').read_text(encoding='utf-8')
            for text in (
                'WaitForChild("Shared", 5):WaitForChild("TreeSpots", 5)',
            ):
                self.assertIn(text, s, 'RusticForms.luau' + "/" + base.name)
            for text in (
                'WaitForChild("Shared"):WaitForChild("TreeSpots")',
            ):
                self.assertNotIn(text, s, 'RusticForms.luau' + "/" + base.name)
        self.assertEqual((BETA / 'RusticForms.luau').read_text(encoding='utf-8'), (MAP / 'RusticForms.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
