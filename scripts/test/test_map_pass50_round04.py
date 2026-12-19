"""Map audit pass 50 round 04: The claim sign post was collidable inside the pass 48 claim prompt radius 6 and could block the player. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round04(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            for text in (
                'local post = part(model, "Sign post"',
                'post.CanCollide = false',
            ):
                self.assertIn(text, s, 'Claim.luau' + "/" + base.name)
            for text in (
                '"Sign post", Vector3.new(0.8, 7.4, 0.8)',
            ):
                self.assertNotIn(text, s, 'Claim.luau' + "/" + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
