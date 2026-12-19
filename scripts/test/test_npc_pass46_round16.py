"""NPC pass 46 round 16: clearAt treats a stair tread or ramp under the feet as a blocking prop."""

from __future__ import annotations

import unittest

from scripts.test import npc_v794_helpers as H
from scripts.test.npc_pass46_helpers import check_fix


class NpcPass46Round16(unittest.TestCase):
    def test_round16_fault(self) -> None:
        check_fix((H.BETA / 'server/TownFolk.luau', H.MAP / 'Server/TownFolk.luau'), **{'section': ('local function clearAt', 'local doors:'), 'needles': ('part.Position.Y + part.Size.Y * 0.5', 'topY <= y + 0.75', 'if not (okTop and finite(topY) and topY <= y + 0.75) then')})


if __name__ == "__main__":
    unittest.main()
