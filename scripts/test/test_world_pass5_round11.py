"""World pass 5 round 11: BETA seam node bookkeeping and stash must skip a missing nodes folder like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_nodes_nil_guards(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local oldNodes = {}\n\tif nodes then\n\t\tfor _, c in ipairs(nodes:GetChildren()) do\n\t\t\toldNodes[c] = true\n\t\tend\n\tend", s, str(p))
            self.assertIn("if nodes then\n\t\tlocal stash = Instance.new(\"Folder\")", s, str(p))
            self.assertIn("if stash.Parent then\n\t\t\t\tstash:Destroy()\n\t\t\tend\n\t\tend)\n\tend", s, str(p))
if __name__ == "__main__": unittest.main()
