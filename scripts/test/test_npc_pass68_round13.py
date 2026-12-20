import unittest
from npc_pass68_helpers import run_safe_connect_spec


class NpcPass68Round13(unittest.TestCase):
    def test_target2_late_joining_object_connects_once_on_heartbeat(self):
        code, out = run_safe_connect_spec(r'''
local owner = {}
local hits = 0
local conn = safeConnect("late.key", owner, "Changed", function() hits += 1 end)
want(conn == nil, "missing signal returns nil quietly")
owner.Changed = signal()
RunService.Heartbeat:Fire()
want(hits == 0, "callback waits for the late signal")
owner.Changed:Fire()
want(hits == 1, "late object connects after heartbeat")
want(PRINTED == 0 and CONNECT_ERRORS == 0, "late join is quiet")
print("PASS68 LATE JOIN OK")
''', "PASS68 LATE JOIN OK")
        self.assertEqual(0, code, out)
        self.assertIn("PASS68 LATE JOIN OK", out)


if __name__ == "__main__":
    unittest.main()
