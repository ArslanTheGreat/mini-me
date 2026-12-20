import unittest
from npc_pass68_helpers import deepwell_src, run_safe_connect_spec


class NpcPass68Round03(unittest.TestCase):
    def test_target1_prompt_hidden_nil_service_is_safe(self):
        src = deepwell_src()
        self.assertIn('safeConnect("deepwell.prompt.Hidden", ProximityPromptService, "PromptHidden"', src)
        code, out = run_safe_connect_spec(r'''
local svc = {}
local ok = pcall(function()
  safeConnect("test.promptHidden", svc, "PromptHidden", function() end)
end)
want(ok, "missing PromptHidden must not error")
RunService.Heartbeat:Fire()
want(PRINTED == 0 and CONNECT_ERRORS == 0, "missing PromptHidden stays quiet")
print("PASS68 PROMPT HIDDEN NIL OK")
''', "PASS68 PROMPT HIDDEN NIL OK")
        self.assertEqual(0, code, out)
        self.assertIn("PASS68 PROMPT HIDDEN NIL OK", out)


if __name__ == "__main__":
    unittest.main()
