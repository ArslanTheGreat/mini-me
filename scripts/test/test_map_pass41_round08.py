"""Map audit pass 41 round 8: RusticLook town cart has wheels on both sides."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticLook.luau"
M = ROOT / "projects/hidden-gems/Server/RusticLook.luau"


class MapPass41Round8(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('for _, side in ipairs({ -1, 1 }) do\n\t\tpart("Cart wheel", cf * CFrame.new(1.9, 1.1, side * 1.67)', s, str(p))
            self.assertIn('for _, side in ipairs({ -1, 1 }) do\n\t\tpart("Cart wheel broken", cf * CFrame.new(-2.0, 1.2, side * 2.0)', s, str(p))
            self.assertNotIn("cf * CFrame.new(1.9, 1.1, 1.7)", s, str(p))
            self.assertNotIn("cf * CFrame.new(-2.0, 0.7, 2.0)", s, str(p))
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
