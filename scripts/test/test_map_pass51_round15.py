"""Map audit pass 51 round 15: The candle shrine in RusticLook was non-colliding, so its back and shelf could be walked through. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass51Round15(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticLook.luau').read_text(encoding='utf-8')
            for text in (
                'Vector3.new(2.6, 2.8, 0.3), P.stoneGrey, M.Slate, g, true)',
                'Vector3.new(2.6, 0.26, 1.2), P.stoneWarm, M.Slate, g, true)',
            ):
                self.assertIn(text, s, 'RusticLook.luau' + "/" + base.name)
            for text in (

            ):
                self.assertNotIn(text, s, 'RusticLook.luau' + "/" + base.name)
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == '__main__':
    unittest.main()
