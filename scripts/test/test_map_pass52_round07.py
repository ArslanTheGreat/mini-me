"""Map audit pass 52 round 07: FindTruth waited for the GirlCards sibling with no timeout inside its boot pcall, so a missing sibling hung boot. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round07(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'FindTruth.luau').read_text(encoding='utf-8')
            for text in (
                'WaitForChild("GirlCards", 5)',
            ):
                self.assertIn(text, s, 'FindTruth.luau' + "/" + base.name)
            for text in (
                'WaitForChild("GirlCards")',
            ):
                self.assertNotIn(text, s, 'FindTruth.luau' + "/" + base.name)
        self.assertEqual((BETA / 'FindTruth.luau').read_text(encoding='utf-8'), (MAP / 'FindTruth.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
