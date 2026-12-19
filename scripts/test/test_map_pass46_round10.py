"""Map audit pass 46 round 10: Claim claim and collect pads were drawn 0.4 thick with no collision (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round10(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            for text in ('Color3.fromRGB(226, 196, 140), Enum.Material.WoodPlanks, { CanCollide = true, CanQuery = true, CanTouch = true })', 'Color3.fromRGB(255, 214, 120), Enum.Material.WoodPlanks, { CanCollide = true, CanQuery = true, CanTouch = true })'):
                self.assertIn(text, s, 'Claim.luau/' + base.name)
            for text in ():
                self.assertNotIn(text, s, 'Claim.luau/' + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
