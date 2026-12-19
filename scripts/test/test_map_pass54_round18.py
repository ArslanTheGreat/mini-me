"""Map audit pass 54 round 18: RideClient pick never chose an owned hoverboard, so the RIDE button opened Gear instead of mounting it. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round18(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'RideClient.luau' == "Ride.luau" else MAPC,):
            s = (base / 'RideClient.luau').read_text(encoding="utf-8")
            self.assertIn('if owned.hoverboard then return "hoverboard" end', s, "RideClient.luau" + "/" + str(base))
            self.assertNotIn('if s.owned then return', s, "RideClient.luau" + "/" + str(base))
            a = s.index('local function pick(s)')
            self.assertIn('if owned.hoverboard then return "hoverboard" end', s[a:], "RideClient.luau" + "/" + str(base))
        self.assertFalse((ROOT / 'projects/hidden-gems-beta/src/client' / 'RideClient.luau').exists(), 'RideClient is map only')


if __name__ == '__main__':
    unittest.main()
