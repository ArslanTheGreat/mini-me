"""Map audit pass 38 round 19: AreaLight.mist rejects non-Vector3 pos and size."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/AreaLight.luau"
M = ROOT / "projects/hidden-gems/Server/AreaLight.luau"


class MapPass38Round19(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then\n\t\tpos = Vector3.new(0, 0, 0)\n\tend\n\tif typeof(size) ~= "Vector3" or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then\n\t\tsize = Vector3.new(1, 1, 1)\n\tend', s, str(p))
            self.assertLess(s.index('if typeof(pos) ~= "Vector3" or pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then\n\t\tpos = Vector3.new(0, 0, 0)\n\tend\n\tif typeof(size) ~= "Vector3" or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then\n\t\tsize = Vector3.new(1, 1, 1)\n\tend'), s.rindex('local m = Instance.new("Part")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
