"""NPC pass 46 round 05: More closes a long conversation instead of paging its extra lines."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round05(unittest.TestCase):
    def test_round05_fault(self) -> None:
        check_fix((H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau'), **{'needles': ('local moreLines = {}', 'if #shown >= MAX_LINES then', 'moreLines[#moreLines + 1] = line', 'suppressNextHide = true', 'if suppressNextHide and not forceHide then', 'if #moreLines > 0 and pageStart + MAX_LINES <= total then')})


if __name__ == "__main__":
    unittest.main()
