"""NPC pass 51 round 16: a resize that puts the open box on the guide closes the talk box."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import check_fix, client_pair


class NpcPass51Round16(unittest.TestCase):
    def test_round16_fault(self) -> None:
        check_fix(client_pair('TalkBox.luau'), **{
            'section': ('local function watch()', 'remote = ReplicatedStorage:WaitForChild'),
            'needles': (
                'if okClear and not clear then',
                'TalkBox.hide()',
            ),
        })


if __name__ == "__main__":
    unittest.main()
