"""Map audit pass 55 round 17: RideClient paint showed STOP for any truthy riding value, including an unknown ride id. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round17(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'RideClient.luau' == "Ride.luau" else MAPC,):
            s = (base / 'RideClient.luau').read_text(encoding="utf-8")
            a = s.index('local function paint()')
            block = s[a:s.index('local function refresh()', a)]
            self.assertIn('if state and type(state.riding) == "string" and KNOWN[state.riding] then\n\t\ttag.Text = "STOP"', block, 'RideClient.luau' + "/" + base.name)
            self.assertNotIn('if state and state.riding then', block, 'RideClient.luau' + "/" + base.name)
        self.assertFalse((ROOT / 'projects/hidden-gems-beta/src/client' / 'RideClient.luau').exists(), 'RideClient is map only')


if __name__ == '__main__':
    unittest.main()
