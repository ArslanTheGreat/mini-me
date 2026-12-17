"""World pass 6 round 18: BETA VillageCavern second seam cut must not cast shadows from transparent parts like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_cut_cast_shadow(self):
        want = "p.CastShadow = d.CastShadow and d.Transparency <= 0.05 and d.Transparency <= 0.05"
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertEqual(s.count(want), 2, str(p))
            self.assertNotIn("p.CastShadow = d.CastShadow\n", s, str(p))
if __name__ == "__main__": unittest.main()
