"""NPC pass 51 round 08: a late profile refreshes guidance quest-giver prompts after restore."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import check_guidance


class NpcPass51Round08(unittest.TestCase):
    def test_round08_fault(self) -> None:
        check_guidance(**{
            'section': ('local state = {}', 'local function trimText(value: any): string'),
            'needles': ('local setPromptsNow: any = nil',),
        })
        check_guidance(**{
            'section': ('local function record(player: Player)', 'local function trimText(value: any): string'),
            'flat': (
                'if setPromptsNow then setPromptsNow() end',
                'if type(profile) == "table" and (hasProgress(s) or hasTalkMemory(s)) then',
                'profile.guide = snapshot(s)',
            ),
        })
        check_guidance(**{
            'section': ('local function setPrompts()', 'local function reportLine'),
            'needles': ('setPromptsNow = setPrompts',),
        })


if __name__ == "__main__":
    unittest.main()
