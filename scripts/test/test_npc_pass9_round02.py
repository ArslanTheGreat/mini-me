"""NPC pass 9 round 02: People.stand, sit and walkLoop refuse a non-Model safely."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round02(unittest.TestCase):

    def test_non_model_refused(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            stand = code[code.index("function People.stand"):code.index("function People.sit")]
            sit = code[code.index("function People.sit"):code.index("local function waypointOk")]
            loop = code[code.index("function People.walkLoop"):code.index("local function animateIdle")]
            self.assertIn("local okModel, isModel = pcall(function()", stand, path)
            self.assertIn("if not okModel or not isModel then", stand, path)
            # Pass 16 source commit aba5500e: sit guards the model IsA inside pcall.
            self.assertIn("local okModel, isModel = pcall(function()", sit, path)
            self.assertIn("if not okModel or not isModel then", sit, path)
            self.assertIn("local okModel, isModel = pcall(function()", loop, path)
            self.assertIn("if not okModel or not isModel then", loop, path)
            self.assertLess(loop.index("if not okModel or not isModel then"),
                            loop.index("model:FindFirstChildOfClass"), path)
        spec = r"""
want(People.stand(nil, CFrame.new(0, 3, 0)) == nil, "stand refuses a missing model")
want(People.sit({ bad = true }, CFrame.new(0, 3, 0)) == nil, "sit refuses a non-model table")
want(People.walkLoop(nil, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4) == nil,
  "walkLoop refuses a missing model before reading it")
print("PASS NPC PASS9 R2")
"""
        if H.luau_binary():
            code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec,
                                   "PASS NPC PASS9 R2", "return People")
            self.assertEqual(0, code, out)
            self.assertIn("PASS NPC PASS9 R2", out)


if __name__ == "__main__":
    unittest.main()
