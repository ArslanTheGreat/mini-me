"""NPC pass 50 round 04: a Save profile that never answers retries on a throttle, not every tick."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_guidance


class NpcPass50Round04(unittest.TestCase):
    def test_round04_fault(self) -> None:
        check_guidance(**{
            'section': ('local state = {}', 'local function trimText(value: any): string'),
            'needles': (
                'local RETRY_SECONDS = 1.5',
                'local retryAt = {}',
                'local nowClock = os.clock()',
                'local nextTry = retryAt[player]',
                'if type(nextTry) == "number" and nowClock < nextTry then',
                'retryAt[player] = nowClock + RETRY_SECONDS',
            ),
            'absent': ('task.spawn', 'task.delay', 'task.wait'),
        })


if __name__ == '__main__':
    unittest.main()
