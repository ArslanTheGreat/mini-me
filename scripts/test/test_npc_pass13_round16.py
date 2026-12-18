"""NPC pass 13 round 16: DeepWell.start replaces a wrong-class DeepWellControl"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round16(unittest.TestCase):

    def test_well_control_class(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function DeepWell.start()"):code.index("control.OnInvoke = function")]
            self.assertIn("local okControl, isControl = pcall(function()", block, path)
            self.assertIn("return control == nil or control:IsA(\"BindableFunction\")", block, path)
            self.assertIn("if control == nil or not okControl or not isControl then", block, path)
            self.assertIn('control = Instance.new("BindableFunction")', block, path)


if __name__ == "__main__":
    unittest.main()
