"""Map audit pass 53 round 05: CuttingControl GiveCore had no profile type guard and no bag cap, so spam could grow the core list without limit. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round05(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            self.assertIn('if type(profile) ~= "table" then', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('if type(profile.cores) ~= "table" then', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('if #profile.cores >= 100 then', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('return false, "bag full"', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertNotIn('profile.cores = profile.cores or {}', s, "CuttingHouse.luau" + "/" + base.name)
        self.assertEqual((BETA / 'CuttingHouse.luau').read_text(encoding='utf-8'), (MAP / 'CuttingHouse.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
