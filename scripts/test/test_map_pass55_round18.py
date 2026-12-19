"""Map audit pass 55 round 18: RideClient bound the RIDE button with no tap lock, so a double tap on a phone sent two toggles on one press. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round18(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'RideClient.luau' == "Ride.luau" else MAPC,):
            s = (base / 'RideClient.luau').read_text(encoding="utf-8")
            self.assertIn('local button, state, asking = nil, nil, false', s, 'RideClient.luau' + "/" + base.name)
            a = s.index('local function bind()')
            block = s[a:s.index('if not bind() then', a)]
            self.assertIn('if asking then return end', block, 'RideClient.luau' + "/" + base.name)
            self.assertIn('asking = true', block, 'RideClient.luau' + "/" + base.name)
            self.assertIn('local answer = ask(id)\n\t\tasking = false', block, 'RideClient.luau' + "/" + base.name)
        self.assertFalse((ROOT / 'projects/hidden-gems-beta/src/client' / 'RideClient.luau').exists(), 'RideClient is map only')


if __name__ == '__main__':
    unittest.main()
