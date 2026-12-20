import unittest
from npc_pass68_helpers import deepwell_src, run_safe_connect_spec


class NpcPass68Round05(unittest.TestCase):
    def test_target1_window_focus_released_nil_is_safe(self):
        src = deepwell_src()
        self.assertIn('safeConnect("deepwell.input.WindowFocusReleased", UserInputService, "WindowFocusReleased", finishWellPress)', src)
        code, out = run_safe_connect_spec(r'''
local svc = {}
local ok = pcall(function()
  safeConnect("test.windowFocus", svc, "WindowFocusReleased", function() end)
end)
want(ok, "missing WindowFocusReleased must not error")
RunService.Heartbeat:Fire()
want(PRINTED == 0 and CONNECT_ERRORS == 0, "missing WindowFocusReleased stays quiet")
print("PASS68 WINDOW FOCUS NIL OK")
''', "PASS68 WINDOW FOCUS NIL OK")
        self.assertEqual(0, code, out)
        self.assertIn("PASS68 WINDOW FOCUS NIL OK", out)


if __name__ == "__main__":
    unittest.main()
