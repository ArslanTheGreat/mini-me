"""NPC pass 10 round 03: People heartbeat skips an entry with no finite anchor."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass10Round03(unittest.TestCase):

    def test_heartbeat_anchor_guard(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            beat = code[code.index("RunService.Heartbeat:Connect"):]
            self.assertIn('if root and root:IsA("BasePart") and root.Parent then', beat, path)
            self.assertIn("local anchor = nil", beat, path)
            self.assertIn("if not anchor then", beat, path)
            self.assertIn("continue", beat[beat.index("if not anchor then"):beat.index("for _, player in ipairs(Players:GetPlayers())")], path)
            self.assertLess(beat.index("if not anchor then"), beat.index("for _, player in ipairs(Players:GetPlayers())"))
            self.assertNotIn("local anchor = if root and root.Parent then root.Position else model:GetPivot().Position", beat, path)


if __name__ == "__main__":
    unittest.main()
