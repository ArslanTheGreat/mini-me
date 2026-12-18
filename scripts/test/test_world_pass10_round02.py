"""World pass 10 round 2: GearPanel floors girl health, charge and dustPerHit before the %d status line.

Fresh fault: applyState checked the three stats were finite numbers but passed them straight to
string.format("%d", ...), so a fractional or huge server value read wrong or errored in the status
line while the socket rows already floored their values.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GearPanel.luau"


class T(unittest.TestCase):
    def test_status_line_uses_floored_stats(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local healthInt = math.floor(girl.health)", s, str(p))
            self.assertIn("local chargeInt = math.floor(girl.charge)", s, str(p))
            self.assertIn("local dustInt = math.floor(girl.dustPerHit)", s, str(p))
            self.assertIn('string.format("%s  |  health %d  |  charge %d  |  tool +%d a hit", girl.name, healthInt, chargeInt, dustInt)', s, str(p))
            self.assertNotIn('girl.name, girl.health, girl.charge,\n\t\tgirl.dustPerHit)', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
