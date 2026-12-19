"""Map audit pass 38 round 15: MoodLight.skipped rejects non-Instance input."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/MoodLight.luau"
M = ROOT / "projects/hidden-gems/Server/MoodLight.luau"


class MapPass38Round15(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(inst) ~= "Instance" then\n\t\treturn true\n\tend', s, str(p))
            self.assertLess(s.index('if typeof(inst) ~= "Instance" then\n\t\treturn true\n\tend'), s.rindex('local node: Instance? = inst'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
