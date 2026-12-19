"""NPC pass 46 round 06: removing an NPC model mid-dialog leaves the talk box and last state stale."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round06(unittest.TestCase):
    def test_round06_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{'needles': ('local function closeLostSpeakers', 'workspace.DescendantRemoving', 'remote:FireClient(player, "", {})', 'lostSpeakerWired')})


if __name__ == "__main__":
    unittest.main()
