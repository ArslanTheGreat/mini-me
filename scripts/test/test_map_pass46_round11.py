"""Map audit pass 46 round 11: Claim fence rails were drawn with no collision on all four sides (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round11(unittest.TestCase):
    def test_fix(self):

        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            self.assertEqual(s.count('Color3.fromRGB(178, 136, 84), Enum.Material.WoodPlanks, { CanCollide = true, CanQuery = true })'), 2, str(base))
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
