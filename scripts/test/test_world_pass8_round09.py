"""World pass 8 round 9: PhotoModeClient must connect a late PlayerGui watcher and drop it on show."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PhotoModeClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "PhotoModeClient.luau"


class T(unittest.TestCase):
    def test_gui_connection_is_tracked_separately(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local guiConn = nil", s, str(p))
            hide = s[s.index("local function hide()"):s.index("local function show()")]
            self.assertIn("if gui and not guiConn then", hide, str(p))
            self.assertIn("guiConn = gui.ChildAdded:Connect(function(g)", hide, str(p))
            self.assertIn("if on and g:IsA(\"ScreenGui\") and g.Enabled and not hidden[g] then", hide, str(p))
            show = s[s.index("local function show()"):s.index("local function toggle()")]
            self.assertIn("if guiConn then", show, str(p))
            self.assertIn("guiConn:Disconnect()", show, str(p))
            self.assertIn("guiConn = nil", show, str(p))
            self.assertIn("table.clear(watchConns)", show, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
