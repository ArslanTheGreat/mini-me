"""World pass 9 round 18: GirlCompanions root() requires a BasePart before callers read its CFrame."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCompanions.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCompanions.luau"


class T(unittest.TestCase):
    def test_root_requires_basepart(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function root()"):s.index("-- ---------------------------------------------------------------- the floating cards")]
            self.assertIn('local r = ch and ch:FindFirstChild("HumanoidRootPart")', body, str(p))
            self.assertIn('if not r or not r:IsA("BasePart") then', body, str(p))
            self.assertIn("return nil", body, str(p))
            self.assertIn("return r", body, str(p))
            self.assertLess(body.index('r:IsA("BasePart")'), body.index("return r"), str(p))
            self.assertNotIn('return ch and ch:FindFirstChild("HumanoidRootPart")', body, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
