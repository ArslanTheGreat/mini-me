"""Map audit pass 44 round 17: town shrine cloth touches the shrine back (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass44Round17(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function shrine"):s.index("local function barrel")]
            self.assertNotIn("Shrine cloth\", cf * CFrame.new(0, 2.5, 0.1)", block, str(p))
            self.assertIn('part("Shrine cloth", cf * CFrame.new(0, 2.5, -0.18), Vector3.new(2.2, 0.5, 0.14), P.plaster, M.Fabric, g)', block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
