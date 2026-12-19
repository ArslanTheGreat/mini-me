"""Map audit pass 55 round 09: Ride.state had no Player guard, trusted a non-table profile or inventory and read raw owned counts, so a corrupt save could error or show a ride. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round09(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            a = s.index('function Ride.state(player)')
            block = s[a:s.index('-- a short hold on the character', a)]
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('local ok, p = pcall(Save.profile, player)', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('type(p.inventory) ~= "table"', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('local count = p.inventory[id]', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('type(count) == "number" and count == count and count > 0', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('if riding ~= nil and (type(riding) ~= "string" or not KIND[riding]) then', block, 'Ride.luau' + "/" + base.name)
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
