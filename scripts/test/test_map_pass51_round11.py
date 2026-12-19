"""Map audit pass 51 round 11: The windlass posts, beam, drum and bucket in RusticLook were non-colliding, so the mine windlass could be walked through. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass51Round11(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticLook.luau').read_text(encoding='utf-8')
            for text in (
                'Vector3.new(0.6, 4.2, 0.6), P.timberDark, M.WoodPlanks, g, true)',
                'Vector3.new(2.6, 1.1, 1.1), P.timberMid, M.WoodPlanks, g, true)',
            ):
                self.assertIn(text, s, 'RusticLook.luau' + "/" + base.name)
            for text in (

            ):
                self.assertNotIn(text, s, 'RusticLook.luau' + "/" + base.name)
        self.assertEqual((BETA / 'RusticLook.luau').read_text(encoding='utf-8'), (MAP / 'RusticLook.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
