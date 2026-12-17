"""World pass 6 round 12: BETA Guidance seamBroke/creatureDown must stash changed daily state like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
class T(unittest.TestCase):
    def test_seam_and_creature_stash(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            for name, end in (("Guidance.seamBroke", "function Guidance.coreTaken"), ("Guidance.creatureDown", "local function sweepCheck")):
                block = s[s.index("function " + name):s.index(end, s.index("function " + name))]
                self.assertIn("local changed = false", block, str(p) + " " + name)
                self.assertIn("if changed then\n\t\tstash(player, s, true)\n\tend", block, str(p) + " " + name)
if __name__ == "__main__": unittest.main()
