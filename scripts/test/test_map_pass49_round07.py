"""Map audit pass 49 round 07: A return to the village zeroed linear velocity but left angular velocity alive. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass49Round07(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'ServerGuard.luau').read_text(encoding='utf-8')
            for text in (
                'root.AssemblyLinearVelocity = Vector3.zero',
                'root.AssemblyAngularVelocity = Vector3.zero',
            ):
                self.assertIn(text, s, 'ServerGuard.luau' + "/" + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'ServerGuard.luau' + "/" + base.name)
        self.assertEqual((BETA / 'ServerGuard.luau').read_text(encoding='utf-8'), (MAP / 'ServerGuard.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
