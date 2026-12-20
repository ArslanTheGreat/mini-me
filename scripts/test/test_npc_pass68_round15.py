import unittest
from npc_pass68_helpers import run_safe_connect_spec


class NpcPass68Round15(unittest.TestCase):
    def test_target2_player_leaves_mid_connect_cleans_quietly(self):
        code, out = run_safe_connect_spec(r'''
local owner = nil
local hits = 0
safeConnect("leave.key", function() return owner end, "Sig", function() hits += 1 end)
owner = { Sig = signal() }
player.alive = false
RunService.Heartbeat:Fire()
owner.Sig:Fire()
want(hits == 0, "no callback after player leaves mid-connect")
want(connections["leave.key"] == nil, "pending connection cleaned on leave")
want(PRINTED == 0 and CONNECT_ERRORS == 0, "player leave is quiet")
print("PASS68 LEAVE MID CONNECT OK")
''', "PASS68 LEAVE MID CONNECT OK")
        self.assertEqual(0, code, out)
        self.assertIn("PASS68 LEAVE MID CONNECT OK", out)


if __name__ == "__main__":
    unittest.main()
