"""NPC pass 9 round 19: DeepWell.spawnGirls clears stale girl references."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round19(unittest.TestCase):

    def test_spawn_clears_girls_table(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            spawn = code[code.index("local function spawnGirls"):code.index("function DeepWell.pulse")]
            self.assertIn("DeepWell.girls = {}", spawn, path)
            self.assertLess(spawn.index("DeepWell.girls = {}"), spawn.index('workspace:FindFirstChild("DeepWellGirls")'), path)
            self.assertIn('DeepWell.girls[girl.id] = model', spawn, path)


if __name__ == "__main__":
    unittest.main()
