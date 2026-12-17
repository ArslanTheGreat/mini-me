"""NPC pass 2 round 15: talk second-press memory is per model instance, not per model name."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round15(unittest.TestCase):
    def test_same_named_second_model_opens_fresh(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("previous.who == model", code, path)
            self.assertIn("last[player] = { who = model, at = now }", code, path)
            self.assertNotIn("previous.who == model.Name", code, path)
        spec = r"""
local first = makeModel("Person_shopkeeper", "Marlow", "Marlow")
local second = makeModel("Person_shopkeeper", "Marlow", "Marlow")
WORKSPACE_MODELS = { first, second }
local player = { Name = "Tester" }
NpcTalk.start()
first:FindFirstChild("HG_TalkPrompt").Triggered:Fire(player)
want(#SENT == 1 and #SENT[1].lines >= 1, "first model opens lines")
second:FindFirstChild("HG_TalkPrompt").Triggered:Fire(player)
want(#SENT == 2, "second talk sent")
want(#SENT[2].lines >= 1, "a different model with the same name must open lines, not close")
print("PASS NPC PASS2 R15")
"""
        code_run, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS2 R15", "return NpcTalk")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS2 R15", out)


if __name__ == "__main__":
    unittest.main()
