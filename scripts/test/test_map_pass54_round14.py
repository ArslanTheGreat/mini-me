"""Map audit pass 54 round 14: PlayerRemoving cleared ride tables without Ride.drop or hold cleanup, so a leaving rider could leave the board and attributes behind. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round14(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            self.assertIn('Players.PlayerRemoving:Connect(function(player)\n\t\tRide.drop(player)', s, "Ride.luau" + "/" + str(base))
            self.assertIn('hold[player] = nil', s, "Ride.luau" + "/" + str(base))
            a = s.index('function Ride.start()')
            block = s[a:s.index('return "Ride ready"', a)]
            self.assertIn('hold[player] = nil', block, "Ride.luau" + "/" + str(base))
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
