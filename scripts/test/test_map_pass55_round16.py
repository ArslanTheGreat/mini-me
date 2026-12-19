"""Map audit pass 55 round 16: RideClient painted bike and reli-bike with the generic RIDE label instead of naming each ride. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round16(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'RideClient.luau' == "Ride.luau" else MAPC,):
            s = (base / 'RideClient.luau').read_text(encoding="utf-8")
            a = s.index('local function paint()')
            block = s[a:s.index('local function refresh()', a)]
            self.assertIn('elseif id == "bike" then\n\t\ttag.Text = "BIKE"\n\t\ttag.TextColor3 = Color3.fromRGB(150, 214, 190)', block, 'RideClient.luau' + "/" + base.name)
            self.assertIn('elseif id == "reli_bike" then\n\t\ttag.Text = "RELI"\n\t\ttag.TextColor3 = Color3.fromRGB(150, 214, 190)', block, 'RideClient.luau' + "/" + base.name)
        self.assertFalse((ROOT / 'projects/hidden-gems-beta/src/client' / 'RideClient.luau').exists(), 'RideClient is map only')


if __name__ == '__main__':
    unittest.main()
