"""World pass 17 round 6: RusticLook.classify rejects a non-BasePart Instance."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/RusticLook.luau'
M = ROOT / 'projects/hidden-gems/Server/RusticLook.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function classify(p)"):s.index("local function paintTarget(inst)")]
            self.assertIn('if typeof(p) ~= "Instance" or not p:IsA("BasePart") then', body, str(p))
            self.assertLess(body.index('not p:IsA("BasePart")'), body.index("local n = string.lower(p.Name)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
