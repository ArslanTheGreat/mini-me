"""Map audit pass 55 round 05: Ride.mount left stale HG_RideBlocked, HG_RideWhy and HG_Gliding attributes from an earlier ride after a fresh mount. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round05(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            a = s.index('function Ride.mount(player, id)')
            block = s[a:s.index('function Ride.toggle(player, id)', a)]
            self.assertIn('player:SetAttribute("HG_RideBlocked", false)\n\tplayer:SetAttribute("HG_RideWhy", nil)\n\tplayer:SetAttribute("HG_Gliding", false)\n\tplayer:SetAttribute("HG_Ride", id)', block, 'Ride.luau' + "/" + base.name)
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
