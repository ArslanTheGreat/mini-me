"""World pass 8 round 17: SeamRush.giveHeavyCore must require a BasePart HumanoidRootPart before CFrame and weld."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamRush.luau"


class T(unittest.TestCase):
    def test_give_heavy_core_checks_root_type(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function giveHeavyCore("):s.index("bankCore = function(")]
            self.assertIn('if not root or not root:IsA("BasePart") or not humanoid then', block, str(p))
            self.assertLess(block.index('if not root or not root:IsA("BasePart") or not humanoid then'), block.index("part.CFrame"), str(p))
            self.assertLess(block.index('if not root or not root:IsA("BasePart") or not humanoid then'), block.index("weld.Part0 = root"), str(p))
            self.assertIn("part.CFrame = (root :: BasePart).CFrame * CFrame.new(0, 2.7, -0.2)", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
