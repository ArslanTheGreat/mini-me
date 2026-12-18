"""World pass 12 round 11: GearPanel.applyState removes stale girl tabs.

Fresh fault: applyState added a tab for each girl in the new state but never removed a tab whose
girl left the state, so an old tab stayed clickable and could select a missing girl.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GearPanel.luau"


class T(unittest.TestCase):
    def test_apply_state_prunes_tabs_and_repairs_active_girl(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("s.girls = girls"):s.index("-- the tabs match the girls the server sent")]
            self.assertIn("local keep = {}", block, str(p))
            self.assertIn("keep[girl.id] = true", block, str(p))
            self.assertIn("for id in pairs(tabs) do", block, str(p))
            self.assertIn("if not keep[id] then", block, str(p))
            self.assertIn("tab:Destroy()", block, str(p))
            self.assertIn("tabs[id] = nil", block, str(p))
            self.assertIn("if not keep[activeGirl] then", block, str(p))
            self.assertIn("activeGirl = girls[1] and girls[1].id or activeGirl", block, str(p))
            self.assertLess(block.index("for _, id in ipairs(stale) do"), block.index("if #girls == 0 then"), str(p))
            self.assertLess(block.index("if not keep[activeGirl] then"), block.index("if #girls == 0 then"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
