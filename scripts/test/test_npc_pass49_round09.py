"""NPC pass 49 round 09: NpcTalk keeps all dialogue lines up to MAX_TOTAL for paging."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import check_fix, server_pair


class NpcPass49Round09(unittest.TestCase):
    def test_round09_fault(self) -> None:
        pair = server_pair('NpcTalk.luau')
        check_fix(pair, **{
            'section': ('local NpcTalk = {}', 'NpcTalk.LINES = {'),
            'needles': ('NpcTalk.MAX_LINES = 3', 'NpcTalk.MAX_TOTAL = 24'),
        })
        check_fix(pair, **{
            'section': ('local function customLinesFor(model)', 'function NpcTalk.linesFor'),
            'needles': ('if #out >= NpcTalk.MAX_TOTAL then',),
            'absent': ('#out >= NpcTalk.MAX_LINES',),
        })
        check_fix(pair, **{
            'section': ('function NpcTalk.linesFor', 'local function inTownFolk'),
            'needles': ('for index = 1, math.min(#chosen, NpcTalk.MAX_TOTAL) do',),
            'absent': ('math.min(#chosen, NpcTalk.MAX_LINES)',),
        })
        check_fix(pair, **{
            'section': ('function NpcTalk.start()', 'local remote = ReplicatedStorage'),
            'needles': (
                'if type(NpcTalk.MAX_TOTAL) ~= "number"',
                'NpcTalk.MAX_TOTAL = 24',
                'NpcTalk.MAX_TOTAL = math.floor(NpcTalk.MAX_TOTAL)',
            ),
        })


if __name__ == '__main__':
    unittest.main()
