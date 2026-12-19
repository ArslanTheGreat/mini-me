"""Map audit pass 55 round 10: Ride.focus had no Player guard and added 1 to a non-finite HG_Focus attribute, so a bad counter stayed bad. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round10(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            a = s.index('function Ride.focus(player, name)')
            block = s[a:s.index('function Ride.start()', a)]
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") then', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('local focus = finiteNumber(tonumber(player:GetAttribute("HG_Focus")) or 0, 0) + 1', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('player:SetAttribute("HG_Focus", focus)', block, 'Ride.luau' + "/" + base.name)
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
