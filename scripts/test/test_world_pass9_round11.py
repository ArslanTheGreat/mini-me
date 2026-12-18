"""World pass 9 round 11: TreeDepthClient canopyOver validates HG_TreeBase is a finite Vector3."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TreeDepthClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "TreeDepthClient.luau"


class T(unittest.TestCase):
    def test_canopy_over_checks_base_attribute(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function canopyOver(root)"):s.index("-- Pass 169: 18 leaf slots")]
            self.assertIn('local attr = p:GetAttribute("HG_TreeBase")', body, str(p))
            self.assertIn('typeof(attr) == "Vector3"', body, str(p))
            for axis in "XYZ":
                self.assertIn(f"attr.{axis} == attr.{axis}", body, str(p))
                self.assertIn(f"math.abs(attr.{axis}) ~= math.huge", body, str(p))
            self.assertIn("then attr else p.Position", body, str(p))
            self.assertLess(body.index('typeof(attr) == "Vector3"'), body.index("local dxz ="), str(p))
            self.assertNotIn('local b = p:GetAttribute("HG_TreeBase") or p.Position', body, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
