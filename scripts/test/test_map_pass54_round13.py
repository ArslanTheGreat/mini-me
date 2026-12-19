"""Map audit pass 54 round 13: Ride.toggle read p.inventory with no profile or inventory type guard. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round13(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            self.assertIn('if type(p) ~= "table" or type(p.inventory) ~= "table" then', s, "Ride.luau" + "/" + str(base))
            self.assertIn('\t\treturn false, "You do not own that"', s, "Ride.luau" + "/" + str(base))
            a = s.index('function Ride.toggle(player, id)')
            block = s[a:s.index('function Ride.state(player)', a)]
            self.assertIn('if type(p) ~= "table" or type(p.inventory) ~= "table" then', block, "Ride.luau" + "/" + str(base))
            self.assertIn('\t\treturn false, "You do not own that"', block, "Ride.luau" + "/" + str(base))
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
