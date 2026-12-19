"""World pass 19 round 1: RusticFinish.cap rejects infinite positions."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/RusticFinish.luau'
M = ROOT / 'projects/hidden-gems/Server/RusticFinish.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function cap(pos, radius, s)"):s.index("function Finish.domes()")]
            self.assertIn('or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge', body, str(p))
            self.assertLess(body.index('math.abs(pos.X) == math.huge'), body.index('local bands = 5'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
