"""Map audit pass 52 round 04: ZoneLight required Shared and CaveLight at top level with unbounded waits and no fallback, so a late shared module hung or red-errored boot. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round04(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'ZoneLight.luau').read_text(encoding='utf-8')
            for text in (
                'local okShared, SharedModule = pcall(function()',
                'ReplicatedStorage:WaitForChild("Shared", 5)',
                'local CaveLight = if okCaveLight and type(CaveLightModule) == "table" then CaveLightModule else {',
            ):
                self.assertIn(text, s, 'ZoneLight.luau' + "/" + base.name)
            for text in (
                'local Shared = ReplicatedStorage:WaitForChild("Shared")',
                'local CaveLight = require(Shared:WaitForChild("CaveLight"))',
            ):
                self.assertNotIn(text, s, 'ZoneLight.luau' + "/" + base.name)
        self.assertEqual((BETA / 'ZoneLight.luau').read_text(encoding='utf-8'), (MAP / 'ZoneLight.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
