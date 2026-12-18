"""World pass 6 round 6: BETA VillageCavern strict spawn and cut-piece types match the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_strict_types(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local pieces: { { any } } = {", s, str(p))
            # Map audit pass 23 (2a19022e) replaced the BasePart cast with an IsA guard.
            self.assertIn('local spawn = if sp and sp:IsA("BasePart") then sp else nil', s, str(p))
            self.assertIn("local spawnX = if spawn then spawn.Position.X else 4000", s, str(p))
            self.assertIn("local sy = if spawn then spawn.Position.Y else 0", s, str(p))
            self.assertIn("local sz = if spawn then spawn.Position.Z else 812", s, str(p))
if __name__ == "__main__": unittest.main()
