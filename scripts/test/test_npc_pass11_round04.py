"""NPC pass 11 round 04: People heartbeat pauses walkers at the validated anchor."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round04(unittest.TestCase):

    def test_walker_stop_uses_anchor(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            beat = code[code.index("RunService.Heartbeat:Connect"):code.index("People.tracked = tracked")]
            self.assertGreaterEqual(beat.count("entry.humanoid:MoveTo(anchor)"), 2, path)
            self.assertNotIn("entry.humanoid:MoveTo(root.Position)", beat, path)


if __name__ == "__main__":
    unittest.main()
