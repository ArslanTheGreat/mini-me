"""Map audit pass 54 round 07: Ride.mount accepted NaN Health as alive because hum.Health <= 0 is false for NaN. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round07(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            self.assertIn('local health = hum and hum.Health', s, "Ride.luau" + "/" + str(base))
            self.assertIn('type(health) ~= "number" or health ~= health or health <= 0', s, "Ride.luau" + "/" + str(base))
            self.assertNotIn('or hum.Health <= 0 then', s, "Ride.luau" + "/" + str(base))
            a = s.index('function Ride.mount(player, id)')
            block = s[a:s.index('function Ride.toggle(player, id)', a)]
            self.assertIn('local health = hum and hum.Health', block, "Ride.luau" + "/" + str(base))
            self.assertIn('type(health) ~= "number" or health ~= health or health <= 0', block, "Ride.luau" + "/" + str(base))
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
