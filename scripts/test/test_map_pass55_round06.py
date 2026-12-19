"""Map audit pass 55 round 06: Ride.drop restored only when worn was set, so a leftover jump record, model or BETA_RideHipBase could keep a modified humanoid. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round06(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            a = s.index('function Ride.drop(player)')
            block = s[a:s.index('Ride.unmount = Ride.drop', a)]
            self.assertIn('local hasBase = hum and hum:GetAttribute("BETA_RideHipBase") ~= nil', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('if worn[player] or jump[player] or hasBase then', block, 'Ride.luau' + "/" + base.name)
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
