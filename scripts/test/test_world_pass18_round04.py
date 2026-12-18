"""World pass 18 round 4: RusticForms.hide rejects a non-BasePart Instance."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/RusticForms.luau'
M = ROOT / 'projects/hidden-gems/Server/RusticForms.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function hide(part)"):s.index("-- the old look, for hiding only.")]
            self.assertIn('if typeof(part) ~= "Instance" or not part:IsA("BasePart") then', body, str(p))
            self.assertIn('return', body, str(p))
            self.assertLess(body.index('not part:IsA("BasePart")'), body.index('part.Transparency = 1'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
