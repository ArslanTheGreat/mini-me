"""World pass 8 round 5: GearPanel must not index a non-table remote reply for its .line status."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GearPanel.luau"


class T(unittest.TestCase):
    def test_remote_replies_are_tables_before_line_reads(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertEqual(3, s.count('if ok and type(fresh) == "table" then'), str(p))
            self.assertNotIn('if ok then\n\t\t\t\t\tapplyState(fresh)', s, str(p))
            self.assertNotIn('if ok then\n\t\tapplyState(fresh)', s, str(p))
            for line in ('status.Text = tostring(fresh.line or "")',
                         'status.Text = string.format("%s: %s", string.upper(activeGirl), tostring(fresh.line or ""))'):
                self.assertIn(line, s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
