"""Map audit pass 54 round 20: RideClient pick trusted a non-table answer and non-table owned without guards. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round20(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'RideClient.luau' == "Ride.luau" else MAPC,):
            s = (base / 'RideClient.luau').read_text(encoding="utf-8")
            self.assertIn('if type(s) ~= "table" then return nil end', s, "RideClient.luau" + "/" + str(base))
            self.assertIn('if type(s.riding) == "string" and s.riding ~= "" then return s.riding end', s, "RideClient.luau" + "/" + str(base))
            self.assertIn('local owned = if type(s.owned) == "table" then s.owned else {}', s, "RideClient.luau" + "/" + str(base))
            self.assertNotIn('if not s then return nil end', s, "RideClient.luau" + "/" + str(base))
            a = s.index('local function pick(s)')
            self.assertIn('if type(s) ~= "table" then return nil end', s[a:], "RideClient.luau" + "/" + str(base))
        self.assertFalse((ROOT / 'projects/hidden-gems-beta/src/client' / 'RideClient.luau').exists(), 'RideClient is map only')


if __name__ == '__main__':
    unittest.main()
