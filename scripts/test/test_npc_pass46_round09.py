"""NPC pass 46 round 09: dying mid-dialog keeps the server talk hold and second press stale."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round09(unittest.TestCase):
    def test_round09_fault(self) -> None:
        check_fix((H.BETA / 'server/NpcTalk.luau', H.MAP / 'Server/NpcTalk.luau'), **{'section': ('function NpcTalk.start()', 'return NpcTalk'), 'needles': ('CharacterRemoving:Connect(function()', 'resetPlayerTalk(player)', 'local okCharacterRemoving')})


if __name__ == "__main__":
    unittest.main()
