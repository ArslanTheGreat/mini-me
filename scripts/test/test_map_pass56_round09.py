"""Map audit pass 56 round 09: AreaLight point rebuilt on existing Lantern stacks PointLights (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/AreaLight.luau", ROOT / "projects/hidden-gems/Server/AreaLight.luau"]

class MapPass56Round09(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('local l = host:FindFirstChild("AreaPool")', s, str(p))
            self.assertIn('if not (l and l:IsA("PointLight")) then', s, str(p))
            self.assertIn('l.Name = "AreaPool"', s, str(p))
            self.assertIn('l.Enabled = true', s, str(p))
            self.assertNotIn('local l = Instance.new("PointLight")', s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
