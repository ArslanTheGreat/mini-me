"""Map audit pass 50 round 18: The climb mark ring copied a world CFrame with the mark tilt, so it could slide off the tilted mark. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round18(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'GreatTreeRoute.luau').read_text(encoding='utf-8')
            for text in (
                'local markCF = CFrame.new(4162.4, 41.0, 759.6) * CFrame.Angles(0, math.rad(-20), 0)',
                'markCF * CFrame.new(0, 0, -0.17) * CFrame.Angles(0, math.pi / 2, 0)',
            ):
                self.assertIn(text, s, 'GreatTreeRoute.luau' + "/" + base.name)
            for text in (
                'CFrame.new(4162.4, 41.0, 759.42)',
            ):
                self.assertNotIn(text, s, 'GreatTreeRoute.luau' + "/" + base.name)
        self.assertEqual((BETA / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), (MAP / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
