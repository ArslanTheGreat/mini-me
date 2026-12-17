"""NPC pass 7 round 08: re-standing or walking a person keeps one tracked entry"""

from __future__ import annotations

import math
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass7Round08(unittest.TestCase):

    def test_single_tracked_entry(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local function untrack(model: Model)", code, path)
            self.assertGreaterEqual(code.count("untrack(model)"), 2, path)
        spec = r"""
local model = People.build({ id = "sitter", name = "Ottilie", role = "sit",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(126, 92, 140),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Hi." } })
model.Parent = { _children = {} }
People.stand(model, CFrame.lookAt(Vector3.new(0, 3, 0), Vector3.new(0, 3, -10)))
want(#People.tracked == 1, "first stand tracked once")
People.stand(model, CFrame.lookAt(Vector3.new(2, 3, 0), Vector3.new(2, 3, -10)))
want(#People.tracked == 1, "second stand replaces old entry, got " .. tostring(#People.tracked))
People.walkLoop(model, { Vector3.new(2, 3, 0), Vector3.new(8, 3, 0) }, 4.5)
want(#People.tracked == 1, "walkLoop replaces old stand entry, got " .. tostring(#People.tracked))
print("PASS NPC PASS7 R8")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS7 R8", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R8", out)


if __name__ == "__main__":
    unittest.main()
