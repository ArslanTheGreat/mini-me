"""NPC pass 50 round 20: leaving clears the guidance retry cooldown so no stale entry leaks."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_guidance


class NpcPass50Round20(unittest.TestCase):
    def test_round20_fault(self) -> None:
        check_guidance(**{
            'section': ('Players.PlayerRemoving:Connect(function(player)', 'for _, player in ipairs(Players:GetPlayers())'),
            'needles': ('state[player] = nil', 'loaded[player] = nil', 'retryAt[player] = nil'),
        })


if __name__ == '__main__':
    unittest.main()
