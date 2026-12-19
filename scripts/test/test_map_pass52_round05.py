"""Map audit pass 52 round 05: TravelDoors waited for the Shared folder with no timeout at top level, so a late Shared folder hung boot. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round05(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'TravelDoors.luau').read_text(encoding='utf-8')
            for text in (
                'local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared", 10)',
            ):
                self.assertIn(text, s, 'TravelDoors.luau' + "/" + base.name)
            for text in (
                'local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")',
            ):
                self.assertNotIn(text, s, 'TravelDoors.luau' + "/" + base.name)
        self.assertEqual((BETA / 'TravelDoors.luau').read_text(encoding='utf-8'), (MAP / 'TravelDoors.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
