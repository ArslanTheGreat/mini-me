"""World pass 6 round 19: BETA VillageCavern must bind Save shutdown like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_bind_shutdown(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            start = s[s.index("function Cavern.start"):]
            self.assertIn('local Save = require(script.Parent:WaitForChild("Save"))', start, str(p))
            self.assertIn("Save.bindShutdown()", start, str(p))
            self.assertLess(start.index("Wallet.start()"), start.index("Save.bindShutdown()"), str(p))
            self.assertLess(start.index("Save.bindShutdown()"), start.index("Landing.start(player)"), str(p))
if __name__ == "__main__": unittest.main()
