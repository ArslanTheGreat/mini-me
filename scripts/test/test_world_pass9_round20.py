"""World pass 9 round 20: GuidePanel draw unlocks only a boolean true live.unlocked."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GuidePanel.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GuidePanel.luau"


class T(unittest.TestCase):
    def test_draw_requires_boolean_true_unlocked(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("draw = function()"):s.index("local shards = state and state.shards")]
            self.assertIn("local unlocked = if live then live.unlocked == true else data.free == true", body, str(p))
            self.assertIn("local open = if entryLive then entryLive.unlocked == true else Guidebook.isFree(entry.floor)", body, str(p))
            self.assertNotIn("if live then live.unlocked else data.free", body, str(p))
            self.assertNotIn("if entryLive then entryLive.unlocked else", body, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
