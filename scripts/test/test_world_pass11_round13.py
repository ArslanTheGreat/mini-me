"""World pass 11 round 13: GearPanel applyState requires a string girl id.

Fresh fault: the girl filter accepted any non-nil id, so a table or instance id became a tabs key
and could error on tab lookup or build a tab with no matching key.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GearPanel.luau"


class T(unittest.TestCase):
    def test_apply_state_requires_string_girl_id(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function applyState(s)"):s.index("s.girls = girls")]
            self.assertIn('if type(girl) == "table" and girl.id ~= nil then', body, str(p))
            self.assertIn('if type(girl.id) == "string" and girl.id ~= "" then', body, str(p))
            self.assertLess(body.index('if type(girl.id) == "string"'), body.index("table.insert(girls, girl)"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
