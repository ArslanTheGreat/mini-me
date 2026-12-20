import unittest
from npc_pass68_helpers import deepwell_src, run_safe_connect_spec, safe_connect_helper_source


class NpcPass68Round16(unittest.TestCase):
    def test_target2_missing_service_shape_quiet_and_no_timer_side_effects(self):
        helper = safe_connect_helper_source()
        self.assertNotIn("task.delay", helper)
        self.assertNotIn("task.spawn", helper)
        self.assertIn("pcall(function()", helper)
        self.assertIn("pendingConnections[key] = request", helper)
        code, out = run_safe_connect_spec(r'''
local svc = {}
local hits = 0
local ok = pcall(function()
  safeConnect("missing.svc", svc, "Signal", function() hits += 1 end)
end)
want(ok, "missing service must not error")
RunService.Heartbeat:Fire()
want(hits == 0, "missing service never fires")
want(PRINTED == 0 and CONNECT_ERRORS == 0, "missing service stays quiet")
print("PASS68 MISSING SERVICE QUIET OK")
''', "PASS68 MISSING SERVICE QUIET OK")
        self.assertEqual(0, code, out)
        self.assertIn("PASS68 MISSING SERVICE QUIET OK", out)


if __name__ == "__main__":
    unittest.main()
