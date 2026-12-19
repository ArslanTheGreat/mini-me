"""NPC pass 19 round 13: NpcTalk triggered handler guards the said line write inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round13(unittest.TestCase):

    def test_said_line_write_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("prompt.Triggered:Connect(function(player)"):code.index("dressed += 1")]
            self.assertIn('pcall(function()\n\t\t\t\t\t\t\tsaid.Value = table.concat(lines, " / ")\n\t\t\t\t\t\tend)', block, path)
            self.assertNotIn('\t\t\t\tsaid.Value = table.concat(lines, " / ")\n\t\t\t\tmodel:SetAttribute("HG_TalkCount"', block, path)


if __name__ == "__main__":
    unittest.main()
