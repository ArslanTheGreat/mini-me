"""Map audit pass 52 round 03: GreatTreeRoute waited on Shared/TreeRoute with no timeout inside its boot pcall, so a late shared folder hung boot instead of falling back. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round03(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'GreatTreeRoute.luau').read_text(encoding='utf-8')
            for text in (
                'WaitForChild("Shared", 5):WaitForChild("TreeRoute", 5)',
            ):
                self.assertIn(text, s, 'GreatTreeRoute.luau' + "/" + base.name)
            for text in (
                'WaitForChild("Shared"):WaitForChild("TreeRoute")',
            ):
                self.assertNotIn(text, s, 'GreatTreeRoute.luau' + "/" + base.name)
        self.assertEqual((BETA / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), (MAP / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
