"""NPC pass 19 round 20: DeepWell.pulse delayed light restore guards the Brightness write inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round20(unittest.TestCase):

    def test_pulse_delayed_light_write_pcall(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("function DeepWell.pulse"):code.index("function DeepWell.cheer")]
            self.assertIn("pcall(function()\n\t\t\t\t\titem.Brightness = was\n\t\t\t\tend)", block, path)
            self.assertIn("if item.Parent then", block, path)
            self.assertIn("local was = item.Brightness", block, path)
            self.assertNotIn("\t\t\tif item.Parent then\n\t\t\t\titem.Brightness = was\n\t\t\tend", block, path)


if __name__ == "__main__":
    unittest.main()
