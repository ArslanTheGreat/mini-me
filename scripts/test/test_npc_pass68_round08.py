import unittest
from npc_pass68_helpers import deepwell_src, run_safe_connect_spec


class NpcPass68Round08(unittest.TestCase):
    def test_target1_player_gui_attribute_signals_nil_method_is_safe(self):
        src = deepwell_src()
        self.assertIn('safeConnect("deepwell.gui.EdgeMenu", playerGui, "GetAttributeChangedSignal", safeRefreshWellPrompt, "EdgeMenu")', src)
        self.assertIn('safeConnect("deepwell.gui.RevealCardOpen", playerGui, "GetAttributeChangedSignal", safeRefreshWellPrompt, "HG_RevealCardOpen")', src)
        code, out = run_safe_connect_spec(r'''
local svc = {}
local ok = pcall(function()
  safeConnect("test.guiAttr", svc, "GetAttributeChangedSignal", function() end, "EdgeMenu")
end)
want(ok, "missing playerGui attribute method must not error")
RunService.Heartbeat:Fire()
want(PRINTED == 0 and CONNECT_ERRORS == 0, "missing playerGui attribute method stays quiet")
print("PASS68 GUI ATTR NIL OK")
''', "PASS68 GUI ATTR NIL OK")
        self.assertEqual(0, code, out)
        self.assertIn("PASS68 GUI ATTR NIL OK", out)


if __name__ == "__main__":
    unittest.main()
