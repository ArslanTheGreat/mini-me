"""Map audit pass 55 round 07: Ride.restore wrote a stale or non-finite BETA_RideHipBase back into HipHeight and skipped the clear when base was false. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round07(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            a = s.index('local function restore(player)')
            block = s[a:s.index('function Ride.drop(player)', a)]
            self.assertIn('local rawBase = hum:GetAttribute("BETA_RideHipBase")', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('if rawBase ~= nil then', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('hum.HipHeight = finiteNumber(rawBase, finiteNumber(hum.HipHeight, 0))', block, 'Ride.luau' + "/" + base.name)
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
