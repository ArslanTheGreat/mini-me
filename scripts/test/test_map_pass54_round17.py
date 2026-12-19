"""Map audit pass 54 round 17: Ride clear ahead ray ignored the ahead slope normal and returned clear when a hoverboard had no ground ahead. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round17(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            self.assertIn('if ahead.Normal.Y < s.normal then return false, ahead.Normal.Y end', s, "Ride.luau" + "/" + str(base))
            self.assertIn('elseif s.kind == "board" then', s, "Ride.luau" + "/" + str(base))
            self.assertIn('return false, "no ground ahead"', s, "Ride.luau" + "/" + str(base))
            a = s.index('local function clear(ch, hum, s)')
            self.assertIn('if ahead.Normal.Y < s.normal then return false, ahead.Normal.Y end', s[a:], "Ride.luau" + "/" + str(base))
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
