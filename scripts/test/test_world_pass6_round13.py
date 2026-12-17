"""World pass 6 round 13: BETA Guidance.start must be idempotent like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
class T(unittest.TestCase):
    def test_start_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local started = false\n\nfunction Guidance.start()\n\tif started then\n\t\treturn\n\tend\n\tstarted = true", s, str(p))
if __name__ == "__main__": unittest.main()
