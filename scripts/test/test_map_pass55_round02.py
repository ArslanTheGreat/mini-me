"""Map audit pass 55 round 02: Ride read Config.walkSpeed with no finite guard, so a bad walk could be restored after a ride or used as fallback speed. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round02(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            a = s.index('local R = Config.equipment.ride')
            block = s[a:s.index('local function spec(id)', a)]
            self.assertIn('local WALK = 18', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('WALK = math.max(1, finiteNumber(Config.walkSpeed, 18))', block, 'Ride.luau' + "/" + base.name)
            self.assertNotIn('local WALK = Config.walkSpeed', block, 'Ride.luau' + "/" + base.name)
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
