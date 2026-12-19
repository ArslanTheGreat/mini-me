"""Map audit pass 55 round 15: RideClient pick treated any truthy owned value as a ride, so a string or number owned flag picked the wrong ride. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round15(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'RideClient.luau' == "Ride.luau" else MAPC,):
            s = (base / 'RideClient.luau').read_text(encoding="utf-8")
            a = s.index('local function pick(s)')
            block = s[a:s.index('local function paint()', a)]
            self.assertIn('local cleanOwned = {}', block, 'RideClient.luau' + "/" + base.name)
            self.assertIn('for id in pairs(KNOWN) do', block, 'RideClient.luau' + "/" + base.name)
            self.assertIn('cleanOwned[id] = s.owned[id] == true', block, 'RideClient.luau' + "/" + base.name)
            self.assertIn('s = { riding = s.riding, owned = cleanOwned }', block, 'RideClient.luau' + "/" + base.name)
        self.assertFalse((ROOT / 'projects/hidden-gems-beta/src/client' / 'RideClient.luau').exists(), 'RideClient is map only')


if __name__ == '__main__':
    unittest.main()
