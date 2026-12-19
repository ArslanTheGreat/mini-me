"""Map audit pass 55 round 01: Ride.spec copied raw Config ride numbers, so a NaN or non-positive speed, normal, step, probe, glide or coast reached WalkSpeed and the clear rays. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round01(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            self.assertIn('local function positiveNumber(value, fallback)', s, 'Ride.luau' + "/" + base.name)
            a = s.index('local function spec(id)')
            block = s[a:s.index('local function part(parent', a)]
            self.assertIn('local defaults = if id == "skates" then', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('speed = positiveNumber(s.speed, defaults.speed)', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('normal = math.clamp(finiteNumber(s.normal, defaults.normal), 0.01, 1)', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('step = math.max(0, finiteNumber(s.step, defaults.step))', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('probe = positiveNumber(s.probe, defaults.probe)', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('glide = math.clamp(finiteNumber(s.glide, defaults.glide), 0, 1)', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('coast = math.max(0, finiteNumber(s.coast, defaults.coast))', block, 'Ride.luau' + "/" + base.name)
            self.assertNotIn('local s = R[id]\n\treturn { speed = s.speed', block, 'Ride.luau' + "/" + base.name)
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
