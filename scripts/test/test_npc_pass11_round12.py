"""NPC pass 11 round 12: TalkBox.short clears punctuation-only short text."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round12(unittest.TestCase):

    def test_punctuation_only_short_line(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            short = code[code.index("local function short("):code.index("local function shortName")]
            self.assertIn('if one ~= "" and not string.match(one, "[%.%!%?]$") then', short, path)
            self.assertNotIn('if not string.match(one, "[%.%!%?]$") then', short, path)


if __name__ == "__main__":
    unittest.main()
