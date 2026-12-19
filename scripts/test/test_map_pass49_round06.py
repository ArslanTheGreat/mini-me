"""Map audit pass 49 round 06: The no-floor fallback added 4 studs to VILLAGE_SPAWN, so the body started floating. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass49Round06(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'ServerGuard.luau').read_text(encoding='utf-8')
            for text in (
                'else Vector3.new(VILLAGE_SPAWN.X, VILLAGE_SPAWN.Y, VILLAGE_SPAWN.Z)',
            ):
                self.assertIn(text, s, 'ServerGuard.luau' + "/" + base.name)
            for text in (
                'VILLAGE_SPAWN + Vector3.new(0, 4, 0)',
            ):
                self.assertNotIn(text, s, 'ServerGuard.luau' + "/" + base.name)
        self.assertEqual((BETA / 'ServerGuard.luau').read_text(encoding='utf-8'), (MAP / 'ServerGuard.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
