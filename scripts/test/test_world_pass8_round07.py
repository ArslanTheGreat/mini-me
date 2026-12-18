"""World pass 8 round 7: GuidePanel must survive malformed state pages, chips, owned and shards."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GuidePanel.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GuidePanel.luau"


class T(unittest.TestCase):
    def test_state_fields_are_guarded(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            for phrase in (
                "local pages = state and state.pages",
                'if type(pages) ~= "table" then',
                'if type(entry) == "table" and entry.id == floor then',
                'if type(shards) ~= "number" or shards ~= shards or shards == math.huge or shards == -math.huge then',
                "local chips = state and state.chips",
                'if type(chips) ~= "table" then',
                "local owned = state and state.owned",
                'local held = type(owned) == "table" and owned[girl.id] == true',
                'note.Text = tostring(answer.line or "Unlocked")',
            ):
                self.assertIn(phrase, s, str(p))
            self.assertNotIn('note.Text = answer.line or "Unlocked"', s, str(p))
            self.assertNotIn("for _, entry in ipairs(state and state.pages or {}) do", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
