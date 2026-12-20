import unittest
from npc_pass68_helpers import deepwell_src, run_old_13


class NpcPass68Round01(unittest.TestCase):
    def test_target1_all_13_old_pass4_9_tests_pass_again(self):
        src = deepwell_src()
        self.assertIn("Pass 68: one safe connection helper", src)
        self.assertIn("local function safeConnect(key, owner, signalName, callback, methodArg)", src)
        result = run_old_13()
        if result["missing"]:
            self.skipTest("no luau binary")
        self.assertEqual(result["ran"], 13)
        self.assertEqual(result["skipped"], 0)
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
