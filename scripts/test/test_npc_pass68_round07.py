import unittest
from npc_pass68_helpers import deepwell_src, run_safe_connect_spec


class NpcPass68Round07(unittest.TestCase):
    def test_target1_player_attribute_signals_nil_method_is_safe(self):
        src = deepwell_src()
        self.assertIn('safeConnect("deepwell.player.DW_Shards", player, "GetAttributeChangedSignal"', src)
        self.assertIn('safeConnect("deepwell.player.TravelNote", player, "GetAttributeChangedSignal", safeRefreshWellPrompt, "BETA_TravelNote")', src)
        code, out = run_safe_connect_spec(r'''
local svc = {}
local ok = pcall(function()
  safeConnect("test.playerAttr", svc, "GetAttributeChangedSignal", function() end, "DW_Shards")
end)
want(ok, "missing player attribute method must not error")
RunService.Heartbeat:Fire()
want(PRINTED == 0 and CONNECT_ERRORS == 0, "missing player attribute method stays quiet")
print("PASS68 PLAYER ATTR NIL OK")
''', "PASS68 PLAYER ATTR NIL OK")
        self.assertEqual(0, code, out)
        self.assertIn("PASS68 PLAYER ATTR NIL OK", out)


if __name__ == "__main__":
    unittest.main()
