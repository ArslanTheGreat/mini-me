"""Map audit pass 52 round 10: BlockyBody required Config through an unbounded top-level WaitForChild on Shared, so a late shared folder hung the early avatar boot. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round10(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'BlockyBody.luau').read_text(encoding='utf-8')
            for text in (
                'ReplicatedStorage:WaitForChild("Shared", 10):WaitForChild("Config", 10)',
            ):
                self.assertIn(text, s, 'BlockyBody.luau' + "/" + base.name)
            for text in (
                'WaitForChild("Shared"):WaitForChild("Config")',
            ):
                self.assertNotIn(text, s, 'BlockyBody.luau' + "/" + base.name)
        self.assertEqual((BETA / 'BlockyBody.luau').read_text(encoding='utf-8'), (MAP / 'BlockyBody.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
