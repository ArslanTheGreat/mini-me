"""World pass 6 round 17: BETA Guidance.canAccept must return false for a missing state like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
class T(unittest.TestCase):
    def test_can_accept_nil_state(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function canAccept"):s.index("local function setPrompts")]
            self.assertIn("local s = state[player]\n\tif not s then\n\t\treturn false\n\tend", block, str(p))
            self.assertNotIn("local s = record(player)", block, str(p))
if __name__ == "__main__": unittest.main()
