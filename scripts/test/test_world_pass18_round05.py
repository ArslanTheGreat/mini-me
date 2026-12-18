"""World pass 18 round 5: RusticShapes.part guards a missing or non-Instance folder."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/RusticShapes.luau'
M = ROOT / 'projects/hidden-gems/Server/RusticShapes.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function part(name, cf, size, colour, material, transparency)"):s.index("local function seed(pos)")]
            self.assertIn('(transparency ~= nil and type(transparency) ~= "number") or typeof(folder) ~= "Instance" then', body, str(p))
            self.assertIn('return nil', body, str(p))
            self.assertLess(body.index('typeof(folder) ~= "Instance"'), body.index('Instance.new("Part")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
