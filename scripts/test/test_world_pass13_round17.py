"""World pass 13 round 17: SeamRush.start guards a non-table cavern argument.

Fresh fault: start(cavern) indexed cavern.TIERS on any truthy cavern, so a string or number
cavern argument errored before the rush loops could start.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamRush.luau"


class T(unittest.TestCase):
    def test_start_guards_cavern_type(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function SeamRush.start(cavern)"):s.index("Players.PlayerRemoving:Connect")]
            guard = 'if type(cavern) == "table" and type(cavern.TIERS) == "table" then\n\t\tcavernTiers = cavern.TIERS\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertNotIn("if cavern and cavern.TIERS then", block, str(p))
            self.assertLess(block.index("started = true"), block.index(guard), str(p))
            self.assertLess(block.index(guard), s.index("Players.PlayerRemoving:Connect"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
