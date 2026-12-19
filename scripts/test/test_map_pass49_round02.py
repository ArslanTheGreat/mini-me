"""Map audit pass 49 round 02: Levelling the spawn pad replaced its CFrame and dropped the authored yaw, so a fresh join faced a random way. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass49Round02(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'ServerGuard.luau').read_text(encoding='utf-8')
            for text in (
                'local oldCF = good.CFrame',
                'good.CFrame = CFrame.new(Vector3.new(good.Position.X, floorY - good.Size.Y * 0.5, good.Position.Z)) * (oldCF - oldCF.Position)',
                '* (oldCF - oldCF.Position)',
            ):
                self.assertIn(text, s, 'ServerGuard.luau' + "/" + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'ServerGuard.luau' + "/" + base.name)
        self.assertEqual((BETA / 'ServerGuard.luau').read_text(encoding='utf-8'), (MAP / 'ServerGuard.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
