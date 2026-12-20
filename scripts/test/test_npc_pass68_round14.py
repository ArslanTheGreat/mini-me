import unittest
from npc_pass68_helpers import run_safe_connect_spec


class NpcPass68Round14(unittest.TestCase):
    def test_target2_client_connects_twice_same_key_no_duplicate(self):
        code, out = run_safe_connect_spec(r'''
local owner = { Sig = signal() }
local hits = 0
local first = safeConnect("double.key", owner, "Sig", function() hits += 1 end)
local second = safeConnect("double.key", owner, "Sig", function() hits += 1 end)
want(first ~= nil and first == second, "second connect returns the same connection")
owner.Sig:Fire()
want(hits == 1, "callback fires once after double connect")
want(PRINTED == 0 and CONNECT_ERRORS == 0, "double connect is quiet")
print("PASS68 DOUBLE CONNECT OK")
''', "PASS68 DOUBLE CONNECT OK")
        self.assertEqual(0, code, out)
        self.assertIn("PASS68 DOUBLE CONNECT OK", out)


if __name__ == "__main__":
    unittest.main()
