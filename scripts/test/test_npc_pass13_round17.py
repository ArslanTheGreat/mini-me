"""NPC pass 13 round 17: DeepWell.pulse bumpLight ignores a non-finite Brightness"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round17(unittest.TestCase):

    def test_pulse_brightness(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function DeepWell.pulse"):code.index("function DeepWell.cheer")]
            self.assertIn("local was = item.Brightness", block, path)
            self.assertIn("if type(was) ~= \"number\" or was ~= was or math.abs(was) == math.huge then", block, path)
            self.assertLess(block.index("local was = item.Brightness"), block.index("item.Brightness = was + add"), path)


if __name__ == "__main__":
    unittest.main()
