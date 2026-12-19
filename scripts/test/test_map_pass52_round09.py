"""Map audit pass 52 round 09: TownFolk required the People sibling with an unbounded top-level WaitForChild, so a late sibling hung boot. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round09(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'TownFolk.luau').read_text(encoding='utf-8')
            for text in (
                'WaitForChild("People", 5)',
            ):
                self.assertIn(text, s, 'TownFolk.luau' + "/" + base.name)
            for text in (
                'WaitForChild("People")',
            ):
                self.assertNotIn(text, s, 'TownFolk.luau' + "/" + base.name)
        self.assertEqual((BETA / 'TownFolk.luau').read_text(encoding='utf-8'), (MAP / 'TownFolk.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
