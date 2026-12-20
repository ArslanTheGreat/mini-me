import unittest
from npc_pass68_helpers import deepwell_src, run_safe_connect_spec


class NpcPass68Round06(unittest.TestCase):
    def test_target1_run_service_heartbeat_nil_is_safe(self):
        src = deepwell_src()
        self.assertIn('safeConnect("deepwell.heartbeat.retry", RunService, "Heartbeat", retryPendingConnections)', src)
        self.assertIn('safeConnect("deepwell.heartbeat.refresh", RunService, "Heartbeat", safeRefreshWellPrompt)', src)
        code, out = run_safe_connect_spec(r'''
local svc = {}
local ok = pcall(function()
  safeConnect("test.heartbeat", svc, "Heartbeat", function() end)
end)
want(ok, "missing Heartbeat must not error")
want(PRINTED == 0 and CONNECT_ERRORS == 0, "missing Heartbeat stays quiet")
print("PASS68 HEARTBEAT NIL OK")
''', "PASS68 HEARTBEAT NIL OK")
        self.assertEqual(0, code, out)
        self.assertIn("PASS68 HEARTBEAT NIL OK", out)


if __name__ == "__main__":
    unittest.main()
