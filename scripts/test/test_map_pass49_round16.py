"""Map audit pass 49 round 16: The rescue zeroed linear velocity but left angular velocity running. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass49Round16(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'FallSave.luau').read_text(encoding='utf-8')
            for text in (
                'root.AssemblyLinearVelocity = Vector3.zero\n\troot.AssemblyAngularVelocity = Vector3.zero\n\troot.CFrame = rec.cf',
            ):
                self.assertIn(text, s, 'FallSave.luau' + "/" + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'FallSave.luau' + "/" + base.name)
        self.assertEqual((BETA / 'FallSave.luau').read_text(encoding='utf-8'), (MAP / 'FallSave.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
