"""World pass 17 round 17: FloorPatch.line guards bad or non-finite endpoints."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/FloorPatch.luau'
M = ROOT / 'projects/hidden-gems/Server/FloorPatch.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function line(from: Vector3, to: Vector3, folder, made: { number })"):s.index("local started = false")]
            self.assertIn('if typeof(from) ~= "Vector3" or typeof(to) ~= "Vector3" then', body, str(p))
            self.assertIn('if from.X ~= from.X or from.Y ~= from.Y or from.Z ~= from.Z or to.X ~= to.X or to.Y ~= to.Y or to.Z ~= to.Z', body, str(p))
            self.assertIn('return', body, str(p))
            self.assertLess(body.index('typeof(from) ~= "Vector3"'), body.index("local delta = to - from"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
