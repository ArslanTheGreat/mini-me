"""NPC pass 2 round 10: NpcTalk.linesFor crashes on a non-string name."""

from __future__ import annotations

import unittest

from scripts.test import npc_pass2_helpers as h


class NpcPass2Round10(unittest.TestCase):
    def test_lines_for_rejects_non_string_names(self) -> None:
        spec = r"""
local ok, lines = pcall(function() return NpcTalk.linesFor(nil) end)
want(ok, "linesFor(nil) must not error: " .. tostring(lines))
want(type(lines) == "table" and #lines == 2 and lines[1] == "Morning.", "nil name gets the default lines")
local ok2, lines2 = pcall(function() return NpcTalk.linesFor(123) end)
want(ok2, "linesFor(123) must not error: " .. tostring(lines2))
want(type(lines2) == "table" and lines2[1] == "Morning.", "non-string name gets the default lines")
local shop = NpcTalk.linesFor("Person_shopkeeper")
want(shop[1] == "Good ore buys good gear.", "string role matching still works")
print("PASS NPC P2 R10")
"""
        h.run_npctalk(spec, "PASS NPC P2 R10")


if __name__ == "__main__":
    unittest.main()
