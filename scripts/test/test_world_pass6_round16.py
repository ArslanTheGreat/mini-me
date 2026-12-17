"""World pass 6 round 16: BETA ServerGuard must measure far spawns from the actual good spawn like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ServerGuard.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "ServerGuard.luau"
class T(unittest.TestCase):
    def test_far_away_ref(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local ref = if good then good.Position else VILLAGE_SPAWN\n\t\t\tlocal farAway = (d.Position - ref).Magnitude > 400", s, str(p))
            self.assertNotIn("local farAway = (d.Position - VILLAGE_SPAWN).Magnitude > 400", s, str(p))
if __name__ == "__main__": unittest.main()
