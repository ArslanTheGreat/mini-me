"""World pass 10 round 8: CloseButton.make rejects a non-string or empty button name.

Fresh fault: every panel calls CloseButton.make, and b.Name = name or "Close" accepted a number,
table or empty string from a caller, which errored or replaced the close button name.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CloseButton.luau"
M = ROOT / "projects" / "hidden-gems" / "Shared" / "CloseButton.luau"


class T(unittest.TestCase):
    def test_name_is_a_non_empty_string(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function CloseButton.make("):s.index("return CloseButton")]
            self.assertIn('if type(name) ~= "string" or name == "" then', block, str(p))
            self.assertIn('name = "Close"', block, str(p))
            self.assertIn("b.Name = name", block, str(p))
            self.assertNotIn('b.Name = name or "Close"', block, str(p))
            self.assertLess(block.index('if type(name) ~= "string"'), block.index("b.Name = name"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
