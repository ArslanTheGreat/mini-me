"""Map audit pass 54 round 12: Ride.toggle dropped the current ride before checking ownership, so an unowned id left the rider dismounted. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round12(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            self.assertIn('local p = Save.profile(player)', s, "Ride.luau" + "/" + str(base))
            self.assertIn('if (p.inventory[id] or 0) <= 0 then return false, "You do not own that" end\n\tif worn[player] then Ride.drop(player) end', s, "Ride.luau" + "/" + str(base))
            a = s.index('function Ride.toggle(player, id)')
            block = s[a:s.index('function Ride.state(player)', a)]
            self.assertIn('local p = Save.profile(player)', block, "Ride.luau" + "/" + str(base))
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
