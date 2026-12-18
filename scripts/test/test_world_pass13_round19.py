"""World pass 13 round 19: PhotoModeClient.hideOne ignores non-Instance entries.

Fresh fault: hideOne indexed hidden[d] and called d:IsA without a first Instance type check, so a
malformed entry in the hide pass errored before the billboard or humanoid check.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PhotoModeClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "PhotoModeClient.luau"


class T(unittest.TestCase):
    def test_hide_one_requires_instance(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function hideOne(d: Instance)"):s.index("local function hide()")]
            guard = 'if typeof(d) ~= "Instance" then\n\t\treturn\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index("if hidden[d] then"), str(p))
            self.assertLess(block.index(guard), block.index("d:IsA("), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
