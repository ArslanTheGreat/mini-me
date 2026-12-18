"""World pass 9 round 4: VillageSnipeHud RenderStepped must require a BasePart root."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "VillageSnipeHud.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "VillageSnipeHud.luau"


class T(unittest.TestCase):
    def test_non_basepart_root_is_ignored(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            loop = s[s.index("RunService.RenderStepped:Connect(function()"):s.index("if total > 0 then")]
            self.assertIn('if root and not root:IsA("BasePart") then root = nil end', loop, str(p))
            self.assertLess(loop.index('root:IsA("BasePart")'), loop.index("if not root or not camera then return end"), str(p))
            self.assertLess(loop.index('root:IsA("BasePart")'), loop.index("local origin = root.Position"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
