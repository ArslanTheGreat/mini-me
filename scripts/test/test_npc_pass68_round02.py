import unittest
from npc_pass68_helpers import deepwell_src, run_safe_connect_spec


class NpcPass68Round02(unittest.TestCase):
    def test_target1_prompt_shown_nil_service_is_safe(self):
        src = deepwell_src()
        self.assertIn('safeConnect("deepwell.prompt.Shown.well", ProximityPromptService, "PromptShown"', src)
        self.assertIn('safeConnect("deepwell.prompt.Shown.other", ProximityPromptService, "PromptShown"', src)
        code, out = run_safe_connect_spec(r'''
local svc = {}
local hits = 0
local ok = pcall(function()
  safeConnect("test.promptShown", svc, "PromptShown", function() hits += 1 end)
end)
want(ok, "missing PromptShown must not error")
RunService.Heartbeat:Fire()
want(hits == 0 and PRINTED == 0 and CONNECT_ERRORS == 0, "missing PromptShown stays quiet")
print("PASS68 PROMPT SHOWN NIL OK")
''', "PASS68 PROMPT SHOWN NIL OK")
        self.assertEqual(0, code, out)
        self.assertIn("PASS68 PROMPT SHOWN NIL OK", out)


if __name__ == "__main__":
    unittest.main()
