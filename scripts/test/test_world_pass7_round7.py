"""World pass 7 round 7: QualityClient LOW must never enable a light that was already off."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "QualityClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "QualityClient.luau"

class T(unittest.TestCase):
    def test_low_light_preserves_disabled_state(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function lowLight("):s.index("\nend", s.index("local function lowLight(")) + 4]
            self.assertIn("local was = savedLights[l]", block, str(p))
            self.assertIn("savedLights[l] = was", block, str(p))
            self.assertIn("l.Enabled = was == true and (index % 2 == 0)", block, str(p))
            self.assertNotIn("l.Enabled = (index % 2 == 0)", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
