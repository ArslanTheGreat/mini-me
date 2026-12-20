import unittest
from npc_pass68_helpers import run_safe_connect_spec


class NpcPass68Round17(unittest.TestCase):
    def test_target2_callback_after_player_leaves_is_dropped_and_disconnected(self):
        code, out = run_safe_connect_spec(r'''
local owner = { Sig = signal() }
local hits = 0
safeConnect("alive.key", owner, "Sig", function() hits += 1 end)
owner.Sig:Fire()
want(hits == 1, "callback fires while player is present")
player.alive = false
owner.Sig:Fire()
want(hits == 1, "callback does not fire after player leaves")
want(connections["alive.key"] == nil, "connection cleaned after leave")
want(PRINTED == 0 and CONNECT_ERRORS == 0, "leave cleanup is quiet")
print("PASS68 LEAVE CALLBACK DROP OK")
''', "PASS68 LEAVE CALLBACK DROP OK")
        self.assertEqual(0, code, out)
        self.assertIn("PASS68 LEAVE CALLBACK DROP OK", out)


if __name__ == "__main__":
    unittest.main()
