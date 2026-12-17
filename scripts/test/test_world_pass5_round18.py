"""World pass 5 round 18: BETA DeepWellClient SHARDS chip must be parented to its gui like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "DeepWellClient.luau"
class T(unittest.TestCase):
    def test_dust_chip_parented(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index("local dustChip = Instance.new(\"Frame\")")
            b = s.index("local dustIcon = Instance.new", a)
            self.assertIn("dustChip.Parent = gui", s[a:b], str(p))
            self.assertIn("dustChip.Name = \"DustChip\"", s[a:b], str(p))
            self.assertIn("corner(dustChip, 10)", s[a:b], str(p))
if __name__ == "__main__": unittest.main()
