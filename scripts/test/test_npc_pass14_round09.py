"""NPC pass 14 round 09: NpcTalk.isPerson rejects a non-Instance model before IsA"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round09(unittest.TestCase):

    def test_is_person_model_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function isPerson"):code.index("local function titleName")]
            self.assertIn("local okModel, isModel = pcall(function()", block, path)
            self.assertIn('return model:IsA("Model")', block, path)
            self.assertIn('if not okModel or not isModel or not model:FindFirstChildOfClass("Humanoid") then', block, path)
            self.assertNotIn('if not model:IsA("Model") or not model:FindFirstChildOfClass("Humanoid") then', block, path)


if __name__ == "__main__":
    unittest.main()
