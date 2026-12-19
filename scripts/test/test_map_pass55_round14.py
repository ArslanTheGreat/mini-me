"""Map audit pass 55 round 14: RideClient pick accepted any riding string, so a corrupt riding value blocked picking an owned ride and sent a bad id to the server. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round14(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'RideClient.luau' == "Ride.luau" else MAPC,):
            s = (base / 'RideClient.luau').read_text(encoding="utf-8")
            self.assertIn('local KNOWN = { skates = true, bike = true, reli_bike = true, hoverboard = true }', s, 'RideClient.luau' + "/" + base.name)
            a = s.index('local function pick(s)')
            block = s[a:s.index('local function paint()', a)]
            self.assertIn('if type(s.riding) == "string" and not KNOWN[s.riding] then', block, 'RideClient.luau' + "/" + base.name)
            self.assertIn('if type(s.riding) == "string" and s.riding ~= "" then return s.riding end', block, 'RideClient.luau' + "/" + base.name)
        self.assertFalse((ROOT / 'projects/hidden-gems-beta/src/client' / 'RideClient.luau').exists(), 'RideClient is map only')


if __name__ == '__main__':
    unittest.main()
