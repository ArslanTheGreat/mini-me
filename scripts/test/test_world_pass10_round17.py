"""World pass 10 round 17: WorldMotionClient registers each part once before collect runs.

Fresh fault: DescendantAdded called addPart as soon as a part appeared, and the delayed collect()
walked the whole workspace again and called addPart on the same parts, so moving and cast entries
were duplicated and double-ticked each frame.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "WorldMotionClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "WorldMotionClient.luau"


class T(unittest.TestCase):
    def test_add_part_dedupes_with_weak_keys(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('local registered = setmetatable({}, { __mode = "k" })', s, str(p))
            fn = s[s.index("local function addPart(d)"):s.index("local function collect()")]
            self.assertIn("if registered[d] then\n\t\treturn\n\tend", fn, str(p))
            self.assertIn("registered[d] = true", fn, str(p))
            self.assertLess(fn.index("if registered[d] then"), fn.index("local n = string.lower(d.Name)"), str(p))
            self.assertLess(fn.index("registered[d] = true"), fn.index("local n = string.lower(d.Name)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
