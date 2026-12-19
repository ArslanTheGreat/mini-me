"""Map audit pass 54 round 09: Ride.mount trusted a corrupt BETA_RideHipBase or HipHeight attribute, so HipHeight could error or float. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round09(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            self.assertIn('local rawBase = hum:GetAttribute("BETA_RideHipBase")', s, "Ride.luau" + "/" + str(base))
            self.assertIn('local base = finiteNumber(rawBase, nil)', s, "Ride.luau" + "/" + str(base))
            self.assertIn('base = finiteNumber(hum.HipHeight, 0)', s, "Ride.luau" + "/" + str(base))
            self.assertIn('finiteNumber(R.boardLift, 0.35)', s, "Ride.luau" + "/" + str(base))
            self.assertIn('finiteNumber(R.seat, 1.0)', s, "Ride.luau" + "/" + str(base))
            a = s.index('local hold = {}')
            self.assertIn('local rawBase = hum:GetAttribute("BETA_RideHipBase")', s[a:], "Ride.luau" + "/" + str(base))
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
