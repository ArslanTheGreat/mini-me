"""NPC pass 9 round 20: DeepWell.cheer ignores a stale or destroyed girl model."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round20(unittest.TestCase):

    def test_cheer_requires_parented_girl(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            cheer = code[code.index("function DeepWell.cheer"):code.index("function DeepWell.start")]
            self.assertIn("if model and model.Parent then", cheer, path)
            self.assertIn('model:SetAttribute("CheerUntil", os.clock() + 3.5)', cheer, path)
            self.assertNotIn("if model then", cheer, path)


if __name__ == "__main__":
    unittest.main()
