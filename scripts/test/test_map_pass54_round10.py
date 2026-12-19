"""Map audit pass 54 round 10: Ride.drop had no Player guard and left stale HG_RideSpeed and HG_RideWhy attributes after dismount. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round10(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            self.assertIn('function Ride.drop(player)\n\tif typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\treturn\n\tend', s, "Ride.luau" + "/" + str(base))
            self.assertIn('player:SetAttribute("HG_RideSpeed", nil)', s, "Ride.luau" + "/" + str(base))
            self.assertIn('player:SetAttribute("HG_RideWhy", nil)', s, "Ride.luau" + "/" + str(base))
            a = s.index('function Ride.drop(player)')
            block = s[a:s.index('Ride.unmount = Ride.drop', a)]
            self.assertIn('player:SetAttribute("HG_RideSpeed", nil)', block, "Ride.luau" + "/" + str(base))
            self.assertIn('player:SetAttribute("HG_RideWhy", nil)', block, "Ride.luau" + "/" + str(base))
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
