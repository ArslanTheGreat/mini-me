"""Map audit pass 54 round 16: Ride clear cast rays from a non-finite root and treated no floor under the rider as clear. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round16(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            self.assertIn('local rp = root.Position', s, "Ride.luau" + "/" + str(base))
            self.assertIn('return false, "bad root"', s, "Ride.luau" + "/" + str(base))
            self.assertIn('if not under then return false, "no floor" end', s, "Ride.luau" + "/" + str(base))
            self.assertNotIn('if not under then return true, 1 end', s, "Ride.luau" + "/" + str(base))
            a = s.index('local function clear(ch, hum, s)')
            self.assertIn('local rp = root.Position', s[a:], "Ride.luau" + "/" + str(base))
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
