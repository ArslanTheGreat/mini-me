"""NPC pass 45 round 03: TalkBox shortName adds the ellipsis past the name cap."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass45_helpers import check_fix


class NpcPass45Round03(unittest.TestCase):
    def test_round03_fault(self) -> None:
        check_fix((H.BETA / 'client/TalkBox.luau', H.MAP / 'Client/TalkBox.luau'), **{'section': ('local function shortName', 'return one'), 'needles': ('if tooLong(cut, MAX_NAME - 3) then', 'cut = clipChars(cut, MAX_NAME - 3)')})


if __name__ == "__main__":
    unittest.main()
