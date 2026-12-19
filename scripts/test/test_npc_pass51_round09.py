"""NPC pass 51 round 09: a late profile finishes a restored step that is already complete."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import check_guidance


class NpcPass51Round09(unittest.TestCase):
    def test_round09_fault(self) -> None:
        check_guidance(**{
            'section': ('local state = {}', 'local function trimText(value: any): string'),
            'needles': ('local advancePlayer: any = nil',),
        })
        check_guidance(**{
            'section': ('local function record(player: Player)', 'local function trimText(value: any): string'),
            'flat': ('if advancePlayer then advancePlayer(player) end',),
        })
        check_guidance(**{
            'section': ('local function advance(player: Player)', 'function Guidance.talkDone'),
            'needles': ('advancePlayer = advance',),
        })


if __name__ == "__main__":
    unittest.main()
