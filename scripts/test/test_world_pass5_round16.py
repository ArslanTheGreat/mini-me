"""World pass 5 round 16: BETA FallSave must watch connections with a stale-character guard and clean them on leave like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau"
class T(unittest.TestCase):
    def test_watch_connections_cleanup(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local watchConns = {}", s, str(p))
            self.assertIn("watchConns[player] = player.CharacterAdded:Connect(function(char)", s, str(p))
            self.assertIn("if player.Character ~= char then\n\t\t\t\treturn\n\t\t\tend", s, str(p))
            self.assertIn("local conn = watchConns[player]\n\t\tif conn then\n\t\t\tconn:Disconnect()\n\t\tend\n\t\twatchConns[player] = nil", s, str(p))
if __name__ == "__main__": unittest.main()
