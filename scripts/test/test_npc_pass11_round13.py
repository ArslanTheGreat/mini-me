"""NPC pass 11 round 13: TalkBox.short trims trailing spaces left by stripped punctuation."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round13(unittest.TestCase):

    def test_trailing_space_before_period(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            short = code[code.index("local function short("):code.index("local function shortName")]
            self.assertIn('one = string.gsub(clean, "%s+$", "")', short, path)
            self.assertNotIn("one = clean", short, path)


if __name__ == "__main__":
    unittest.main()
