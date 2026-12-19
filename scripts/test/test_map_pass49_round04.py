"""Map audit pass 49 round 04: With no good village spawn the guard left no floor, so a join could land at 0,0,0. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass49Round04(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'ServerGuard.luau').read_text(encoding='utf-8')
            for text in (
                'local fallbackY = measureFloor(VILLAGE_SPAWN.X, VILLAGE_SPAWN.Z, VILLAGE_SPAWN.Y + 2) or (VILLAGE_SPAWN.Y - 1.5)',
                'placeSpawnFloor(VILLAGE_SPAWN.X, fallbackY, VILLAGE_SPAWN.Z, 12, 12)',
            ):
                self.assertIn(text, s, 'ServerGuard.luau' + "/" + base.name)
            for text in (
                'the guard leaves the spawns as they are',
            ):
                self.assertNotIn(text, s, 'ServerGuard.luau' + "/" + base.name)
        self.assertEqual((BETA / 'ServerGuard.luau').read_text(encoding='utf-8'), (MAP / 'ServerGuard.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
