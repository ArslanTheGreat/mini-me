"""Map audit pass 51 round 10: The RusticLook part helper forced every prop to CanCollide=false with no solid option, so all big props could be walked through. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass51Round10(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticLook.luau').read_text(encoding='utf-8')
            for text in (
                'local function part(name, cf, size, colour, material, parent, solid)',
                'p.CanCollide = solid and true or false',
            ):
                self.assertIn(text, s, 'RusticLook.luau' + "/" + base.name)
            for text in (

            ):
                self.assertNotIn(text, s, 'RusticLook.luau' + "/" + base.name)
        self.assertEqual((BETA / 'RusticLook.luau').read_text(encoding='utf-8'), (MAP / 'RusticLook.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
