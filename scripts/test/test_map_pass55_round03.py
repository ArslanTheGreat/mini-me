"""Map audit pass 55 round 03: Ride.mount and the skates and bike models trusted a root or foot CFrame with non-finite position, creating NaN ride parts. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round03(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            self.assertIn('local function finiteVector(v)', s, 'Ride.luau' + "/" + base.name)
            self.assertIn('local function finiteCFrame(cf)', s, 'Ride.luau' + "/" + base.name)
            self.assertIn('and finiteCFrame(foot.CFrame) then', s, 'Ride.luau' + "/" + base.name)
            self.assertIn('not root or not root:IsA("BasePart") or not finiteCFrame(root.CFrame) then', s, 'Ride.luau' + "/" + base.name)
            self.assertIn('if not finiteCFrame(root.CFrame) then\n\t\treturn false, "Wait for your character"\n\tend', s, 'Ride.luau' + "/" + base.name)
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
