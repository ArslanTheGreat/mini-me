"""World pass 9 round 2: ToolInput cooldownOf must reject non-finite Cooldown attributes."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "ToolInput.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "ToolInput.luau"


class T(unittest.TestCase):
    def test_cooldown_rejects_nan_and_infinity(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            fn = s[s.index("local function cooldownOf"):s.index("local lastUse")]
            self.assertIn('if type(cd) ~= "number" or cd ~= cd or cd == math.huge or cd == -math.huge or cd <= 0 then', fn, str(p))
            self.assertIn("return 0.4", fn, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
