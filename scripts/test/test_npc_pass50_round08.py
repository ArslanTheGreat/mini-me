"""NPC pass 50 round 08: dying or respawning mid-talk closes the client box and its page attributes."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass50_helpers import check_fix, server_pair


class NpcPass50Round08(unittest.TestCase):
    def test_round08_fault(self) -> None:
        check_fix(server_pair('NpcTalk.luau'), **{
            'section': ('local function resetPlayerTalk(player)', 'local function closeLostSpeakers()'),
            'needles': (
                'local remote = activeRemote',
                'if remote:IsA("RemoteEvent") then',
                'remote:FireClient(player, "", {})',
            ),
        })


if __name__ == '__main__':
    unittest.main()
