"""NPC pass 49 round 08 refreshed: origin removed the dark tier step; tick keeps the guarded root read."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass49_helpers import H, check_guidance


class NpcPass49Round08(unittest.TestCase):
    def test_round08_fault(self) -> None:
        check_guidance(**{
            'section': ('local function tick()', 'function Guidance.report'),
            'needles': ('local rootY = nil', 'if root and root:IsA("BasePart") then', 'rootY = pos.Y'),
            'absent': ('if rootY and rootY < -55 then',),
        })
        for path in (H.BETA / "server/Guidance.luau", H.MAP / "Server/Guidance.luau"):
            code = H.code_only(H.text(path))
            self.assertNotIn('s.dark = 1', code, path)


if __name__ == '__main__':
    unittest.main()
