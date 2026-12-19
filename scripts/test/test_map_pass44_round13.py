"""Map audit pass 44 round 13: rope-hook coils stack up to the hook (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Clutter.luau"
M = ROOT / "projects/hidden-gems/Server/Clutter.luau"


class MapPass44Round13(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function ropeHook"):s.index("local function bucket")]
            self.assertNotIn("CFrame.new(0, 1.9, 0)", block, str(p))
            self.assertNotIn("1.7 - i * 0.22", block, str(p))
            self.assertIn('bx("Rope hook", cf * CFrame.new(0, 1.72, 0), Vector3.new(0.12, 0.3, 0.12)', block, str(p))
            self.assertIn("CFrame.new(0, 1.48 - (i - 1) * 0.18, 0)", block, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
