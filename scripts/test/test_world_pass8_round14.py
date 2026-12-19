"""World pass 8 round 14: SprintBar must reject a non-BasePart HumanoidRootPart before setting Adornee."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "SprintBar.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "SprintBar.luau"


class T(unittest.TestCase):
    def test_root_must_be_basepart_before_adornee(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function update()"):s.index("RunService.RenderStepped")]
            self.assertIn('local okChar, root = pcall(function()\n\t\treturn character and character:FindFirstChild("HumanoidRootPart")\n\tend)', block, str(p))
            self.assertIn('if root and not root:IsA("BasePart") then\n\t\troot = nil\n\tend', block, str(p))
            self.assertLess(block.index('if root and not root:IsA("BasePart") then'), block.index("billboard.Adornee = root"), str(p))
            self.assertLess(block.index("local okChar, root = pcall"), block.index('if root and not root:IsA("BasePart") then'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
