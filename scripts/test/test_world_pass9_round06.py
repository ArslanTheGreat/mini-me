"""World pass 9 round 6: GearPanel applyState drops girls with non-finite stats."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GearPanel.luau"


class T(unittest.TestCase):
    def test_apply_state_requires_finite_stats(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function applyState(s)"):s.index("s.girls = girls")]
            for field in ("health", "charge", "dustPerHit"):
                self.assertIn(f"girl.{field} == girl.{field}", body, str(p))
                self.assertIn(f"math.abs(girl.{field}) ~= math.huge", body, str(p))
            self.assertLess(body.index("girl.health == girl.health"), body.index("table.insert(girls, girl)"), str(p))
            self.assertLess(body.index("math.abs(girl.dustPerHit) ~= math.huge"), body.index("table.insert(girls, girl)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
