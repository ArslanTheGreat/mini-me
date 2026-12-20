import unittest
from npc_pass60_helpers import people


class NpcPass60Round06(unittest.TestCase):
    def test_prune_removes_dead_and_stale_entries_anywhere(self):
        src = people()
        self.assertIn("local function facingTurnPrune(now: number) local active = {} for i = facingTurnHead, #facingTurnQueue do local entry = facingTurnQueue[i] local asked = entry and entry.__facingAskedAt if entry ~= nil and walkerAlive(entry) and type(asked) == \"number\" and now - asked <= FACING_TURN_STALE_SECONDS then table.insert(active, entry) elseif entry ~= nil then entry.__facingQueued = false end end facingTurnQueue = active facingTurnHead = 1 end", src)
        self.assertIn("local function facingTurnDropStale(now: number) facingTurnPrune(now) while facingTurnHead <= #facingTurnQueue do", src)


if __name__ == "__main__":
    unittest.main()
