"""Map audit pass 50 round 06: The claim sign post ran 1.45 studs up through the sign board face. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round06(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            for text in (
                'local signY, signHeight = 8.2, 4.5',
                'local postHeight = signY - signHeight / 2',
            ):
                self.assertIn(text, s, 'Claim.luau' + "/" + base.name)
            for text in (
                'Vector3.new(0.8, 7.4, 0.8)',
            ):
                self.assertNotIn(text, s, 'Claim.luau' + "/" + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
