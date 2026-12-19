"""NPC pass 48 round 02: the NPC hint target follows the live person's root."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass48_helpers import check_guidance


class NpcPass48Round02(unittest.TestCase):
    def test_round02_fault(self) -> None:
        check_guidance(**{
            'section': ('local function npcInfoFor(player: Player, spec: any)', 'local function npcHintFor'),
            'needles': (
                'local folk = workspace:FindFirstChild("TownFolk")',
                'local model = folk and folk:FindFirstChild(spec.model)',
                'local root = model:FindFirstChild("HumanoidRootPart")',
                'target = pos',
            ),
        })


if __name__ == '__main__':
    unittest.main()
