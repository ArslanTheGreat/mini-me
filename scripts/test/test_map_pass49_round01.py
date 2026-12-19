"""Map audit pass 49 round 01: villageSpawn accepted any BasePart named HG_Spawn, including a stray under-map or far part. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass49Round01(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'ServerGuard.luau').read_text(encoding='utf-8')
            for text in (
                'spawn:IsA("SpawnLocation") and spawn.Position.Y >= DEAD_LINE',
                '(spawn.Position - VILLAGE_SPAWN).Magnitude <= SPAWN_RADIUS',
            ):
                self.assertIn(text, s, 'ServerGuard.luau' + "/" + base.name)
            for text in (
                'if spawn and spawn:IsA("BasePart") then',
            ):
                self.assertNotIn(text, s, 'ServerGuard.luau' + "/" + base.name)
        self.assertEqual((BETA / 'ServerGuard.luau').read_text(encoding='utf-8'), (MAP / 'ServerGuard.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
