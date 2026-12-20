import unittest
from npc_pass68_helpers import deepwell_src, run_safe_connect_spec


class NpcPass68Round04(unittest.TestCase):
    def test_target1_user_input_input_ended_nil_is_safe(self):
        src = deepwell_src()
        self.assertIn('safeConnect("deepwell.input.InputEnded", UserInputService, "InputEnded"', src)
        code, out = run_safe_connect_spec(r'''
local svc = {}
local ok = pcall(function()
  safeConnect("test.inputEnded", svc, "InputEnded", function() end)
end)
want(ok, "missing InputEnded must not error")
RunService.Heartbeat:Fire()
want(PRINTED == 0 and CONNECT_ERRORS == 0, "missing InputEnded stays quiet")
print("PASS68 INPUT ENDED NIL OK")
''', "PASS68 INPUT ENDED NIL OK")
        self.assertEqual(0, code, out)
        self.assertIn("PASS68 INPUT ENDED NIL OK", out)


if __name__ == "__main__":
    unittest.main()
