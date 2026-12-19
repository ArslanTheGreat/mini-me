"""NPC pass 51 round 10: finishing the chain clears the guidance target so no stale hint remains."""

from __future__ import annotations

import unittest

from scripts.test.npc_pass51_helpers import H


class NpcPass51Round10(unittest.TestCase):
    def test_round10_fault(self) -> None:
        for path in (H.BETA / 'server/Guidance.luau', H.MAP / 'Server/Guidance.luau'):
            code = H.code_only(H.text(path))
            start = code.index('setIf(player, "Q_Title", "FIELD WORK IS OPEN")')
            done_end = code.index('publishDaily(player)', start)
            block = code[start:done_end]
            self.assertIn('setIf(player, "Q_Target", WELL_SPOT)', block, path)
            self.assertNotIn('setIf(player, "Q_Target", nil)', block, path)
            self.assertIn('setIf(player, "Q_NpcHint", "")', block, path)
            self.assertIn('setIf(player, "Q_NpcActive", false)', block, path)


if __name__ == "__main__":
    unittest.main()
