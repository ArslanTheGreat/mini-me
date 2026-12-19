"""Map audit pass 52 round 08: FloorPatch waited for the GirlCards sibling with no timeout inside its boot pcall, so a missing sibling hung the floor patch. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round08(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'FloorPatch.luau').read_text(encoding='utf-8')
            for text in (
                'WaitForChild("GirlCards", 5)',
            ):
                self.assertIn(text, s, 'FloorPatch.luau' + "/" + base.name)
            for text in (
                'WaitForChild("GirlCards")',
            ):
                self.assertNotIn(text, s, 'FloorPatch.luau' + "/" + base.name)
        self.assertEqual((BETA / 'FloorPatch.luau').read_text(encoding='utf-8'), (MAP / 'FloorPatch.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
