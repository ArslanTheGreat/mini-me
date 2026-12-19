"""Map audit pass 54 round 08: Ride.mount accepted any HumanoidRootPart child without checking it is a BasePart. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round08(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            self.assertIn('local root = ch and ch:FindFirstChild("HumanoidRootPart")', s, "Ride.luau" + "/" + str(base))
            self.assertIn('root and root:IsA("BasePart")', s, "Ride.luau" + "/" + str(base))
            a = s.index('function Ride.mount(player, id)')
            block = s[a:s.index('function Ride.toggle(player, id)', a)]
            self.assertIn('local root = ch and ch:FindFirstChild("HumanoidRootPart")', block, "Ride.luau" + "/" + str(base))
            self.assertIn('root and root:IsA("BasePart")', block, "Ride.luau" + "/" + str(base))
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
