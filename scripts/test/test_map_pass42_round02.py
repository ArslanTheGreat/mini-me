"""Map audit pass 42 round 02: cloud builds both cut corners (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticShapes.luau"
M = ROOT / "projects/hidden-gems/Server/RusticShapes.luau"


class MapPass42Round02(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function cloud"):s.index("local GROUPS = {")]
            self.assertEqual(block.count('part("Cloud edge"'), 2, str(p))
            self.assertIn("pos.X + w * 0.28, pos.Y + 0.5, pos.Z - size.Z * 0.2", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
