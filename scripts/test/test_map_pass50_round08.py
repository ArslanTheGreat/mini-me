"""Map audit pass 50 round 08: The claim text list filled the whole board width, so long names and trickle lines could clip on the edge. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round08(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            for text in (
                'list.Size = UDim2.fromScale(0.94, 1)',
                'list.Position = UDim2.fromScale(0.03, 0)',
            ):
                self.assertIn(text, s, 'Claim.luau' + "/" + base.name)
            for text in (
                'list.Size = UDim2.fromScale(1, 1)',
            ):
                self.assertNotIn(text, s, 'Claim.luau' + "/" + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
