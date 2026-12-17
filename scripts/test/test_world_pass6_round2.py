"""World pass 6 round 2: VaultFix map copy realigns with BETA and carries the vault pocket plug."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VaultFix.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VaultFix.luau"
class T(unittest.TestCase):
    def test_map_copy_realigned(self):
        s = B.read_text(encoding="utf-8")
        self.assertIn('plug.Name = "HG_VaultPocketPlug"', s)
        self.assertEqual(s, M.read_text(encoding="utf-8"))
if __name__ == "__main__": unittest.main()
