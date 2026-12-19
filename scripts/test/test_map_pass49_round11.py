"""Map audit pass 49 round 11: A spawn at a full town or an event NPC placed the player inside the NPC or a prop. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass49Round11(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'ServerGuard.luau').read_text(encoding='utf-8')
            for text in (
                'local function clearSpawnSpot(char, cf: CFrame): CFrame',
                'Vector3.new(0, 0, 2), Vector3.new(0, 0, -2)',
                'workspace:GetPartBoundsInBox(cf * CFrame.new(0, 0.8, 0), Vector3.new(3.2, 5.6, 3.2), overlap)',
            ):
                self.assertIn(text, s, 'ServerGuard.luau' + "/" + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'ServerGuard.luau' + "/" + base.name)
        self.assertEqual((BETA / 'ServerGuard.luau').read_text(encoding='utf-8'), (MAP / 'ServerGuard.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
