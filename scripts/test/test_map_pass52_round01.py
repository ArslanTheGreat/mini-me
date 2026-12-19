"""Map audit pass 52 round 01: Clutter required Roster at top level with an unbounded WaitForChild, so boot could hang if Shared/Roster arrived late. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round01(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Clutter.luau').read_text(encoding='utf-8')
            for text in (
                'ReplicatedStorage:WaitForChild("Shared", 5):WaitForChild("Roster", 5)',
                'local Roster = if okRoster and type(RosterModule) == "table" then RosterModule else {}',
            ):
                self.assertIn(text, s, 'Clutter.luau' + "/" + base.name)
            for text in (
                'local Roster = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Roster"))',
            ):
                self.assertNotIn(text, s, 'Clutter.luau' + "/" + base.name)
        self.assertEqual((BETA / 'Clutter.luau').read_text(encoding='utf-8'), (MAP / 'Clutter.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
