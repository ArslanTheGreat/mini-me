"""Map audit pass 54 round 15: The ride Heartbeat treated NaN Health as alive and did not check the root BasePart class. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round15(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            self.assertIn('local root = ch and ch:FindFirstChild("HumanoidRootPart")', s, "Ride.luau" + "/" + str(base))
            self.assertIn('local health = hum and hum.Health', s, "Ride.luau" + "/" + str(base))
            self.assertIn('type(health) ~= "number" or health ~= health or health <= 0', s, "Ride.luau" + "/" + str(base))
            self.assertNotIn('if not (hum and hum.Health > 0 and ch:FindFirstChild("HumanoidRootPart")) then', s, "Ride.luau" + "/" + str(base))
            a = s.index('RunService.Heartbeat:Connect(function()')
            self.assertIn('local root = ch and ch:FindFirstChild("HumanoidRootPart")', s[a:], "Ride.luau" + "/" + str(base))
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
