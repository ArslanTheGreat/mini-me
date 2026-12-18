"""World pass 20 round 5: RusticLook.part rejects non-finite cf or size."""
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
            body = s[s.index("local function part(name, cf, size, colour, material, parent)"):s.index("-- Ground under a point, ignoring our own decoration and the characters.")]
            self.assertIn("cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z", body, str(p))
            self.assertIn("math.abs(cf.X) == math.huge", body, str(p))
            self.assertIn("size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z", body, str(p))
            self.assertLess(body.index("cf.X ~= cf.X"), body.index('Instance.new("Part")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
