"""Map audit pass 55 round 12: The Ride remote called Save.toast and Ride.focus unprotected, so a toast or focus error could break the toggle answer. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round12(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            a = s.index('function Ride.start()')
            block = s[a:s.index('RunService.Heartbeat:Connect(function()', a)]
            self.assertIn('pcall(function()\n\t\t\t\t\tSave.toast(player, why)\n\t\t\t\tend)', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('pcall(function()\n\t\t\t\t\tRide.focus(player, id)\n\t\t\t\tend)', block, 'Ride.luau' + "/" + base.name)
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
