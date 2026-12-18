"""World pass 9 round 8: TravelDoors portal loop requires a BasePart root."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "TravelDoors.luau"


class T(unittest.TestCase):
    def test_portal_nearest_player_ignores_non_basepart_root(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            loop = s[s.index("local function startPortalLoop("):s.index("-- ---------------------------------------------------------------- the start")]
            self.assertIn('if root and not root:IsA("BasePart") then', loop, str(p))
            self.assertIn("root = nil", loop, str(p))
            self.assertLess(loop.index('root:IsA("BasePart")'), loop.index("if root then"), str(p))
            self.assertLess(loop.index('root:IsA("BasePart")'), loop.index("(root :: any).Position"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
