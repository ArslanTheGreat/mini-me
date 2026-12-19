"""World pass 10 round 11: TreeDepthClient tick accepts only a BasePart HumanoidRootPart.

Fresh fault: tick took any child named HumanoidRootPart and read root.Position every frame, so a
Folder or other non-BasePart root errored the canopy walk check and leaf burst.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TreeDepthClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "TreeDepthClient.luau"


class T(unittest.TestCase):
    def test_tick_requires_basepart_root(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local root = char and char:FindFirstChild(\"HumanoidRootPart\")"):s.index("if lastRoot ~= root then")]
            self.assertIn('if root and not root:IsA("BasePart") then', block, str(p))
            self.assertIn("root = nil", block, str(p))
            self.assertIn("if not cam or not root then", block, str(p))
            self.assertLess(block.index('root:IsA("BasePart")'), block.index("if not cam or not root then"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
