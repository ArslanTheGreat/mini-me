"""World pass 6 round 4: DayCycle map copy realigns with BETA dimmer daylight rows."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DayCycle.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "DayCycle.luau"
class T(unittest.TestCase):
    def test_map_copy_realigned(self):
        s = B.read_text(encoding="utf-8")
        row = next(l for l in s.splitlines() if "h = 12.0" in l)
        self.assertIn("b = 1.12", row)
        self.assertIn("exp = 0.00", row)
        self.assertEqual(s, M.read_text(encoding="utf-8"))
if __name__ == "__main__": unittest.main()
