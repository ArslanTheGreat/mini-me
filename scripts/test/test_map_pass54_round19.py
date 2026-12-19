"""Map audit pass 54 round 19: RideClient painted the hoverboard as the generic RIDE label and the no-ride message did not name the hoverboard. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round19(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'RideClient.luau' == "Ride.luau" else MAPC,):
            s = (base / 'RideClient.luau').read_text(encoding="utf-8")
            self.assertIn('elseif id == "hoverboard" then', s, "RideClient.luau" + "/" + str(base))
            self.assertIn('tag.Text = "BOARD"', s, "RideClient.luau" + "/" + str(base))
            self.assertIn('tag.TextColor3 = Color3.fromRGB(214, 168, 96)', s, "RideClient.luau" + "/" + str(base))
            self.assertIn('skates, bike, reli-bike and the hoverboard', s, "RideClient.luau" + "/" + str(base))
        self.assertFalse((ROOT / 'projects/hidden-gems-beta/src/client' / 'RideClient.luau').exists(), 'RideClient is map only')


if __name__ == '__main__':
    unittest.main()
