import unittest
from npc_pass63_helpers import GUIDANCE_BETA, GUIDANCE_MAP, HUD_LAYOUT_BETA, HUD_LAYOUT_MAP, guard_changed, manifest, read, sha256
from npc_pass66_helpers import DEEPWELL_BETA, DEEPWELL_MAP, deepwell_src
from npc_pass68_helpers import FIXED_NIL_KEYS, run_old_13, run_safe_connect_spec


class NpcPass68Round20(unittest.TestCase):
    def test_pass68_full_contract_hash_guard_pairs_and_validation(self):
        recorded = manifest()["files"]
        self.assertEqual(len(recorded), 26)
        self.assertEqual(len(set(path.rsplit("/", 1)[-1].rsplit(".", 1)[0] for path in recorded)), 13)
        digests = {path: sha256(path) for path in recorded}
        self.assertEqual(guard_changed(digests, recorded), [])
        self.assertEqual(recorded[HUD_LAYOUT_BETA], "ffa0c3ee62ca22f34ba1b8826e7eee3f38bb842017435e178fb2efcf61fa2631")
        self.assertEqual(recorded[HUD_LAYOUT_MAP], recorded[HUD_LAYOUT_BETA])
        self.assertEqual(recorded[GUIDANCE_BETA], "ca1fdb4e67b23ffed3b489eb670513fbf28f553c021040cdaf664f8ecb80e72e")
        self.assertEqual(recorded[GUIDANCE_MAP], recorded[GUIDANCE_BETA])
        self.assertEqual(read(DEEPWELL_BETA), read(DEEPWELL_MAP))
        src = deepwell_src()
        for key in FIXED_NIL_KEYS:
            self.assertIn(key, src)
        self.assertIn("Pass 68: one safe connection helper", src)
        result = run_old_13()
        if not result["missing"]:
            self.assertEqual(result["ran"], 13)
            self.assertEqual(result["failures"], [])
            self.assertEqual(result["errors"], [])
        code, out = run_safe_connect_spec(r'''
local owner = {}
local hits = 0
safeConnect("full.key", owner, "Sig", function() hits += 1 end)
owner.Sig = signal()
RunService.Heartbeat:Fire()
safeConnect("full.key", owner, "Sig", function() hits += 1 end)
owner.Sig:Fire()
want(hits == 1, "one callback after late join and double connect")
want(PRINTED == 0 and CONNECT_ERRORS == 0, "full path quiet")
print("PASS68 FULL CONTRACT OK")
''', "PASS68 FULL CONTRACT OK")
        self.assertEqual(0, code, out)
        self.assertIn("PASS68 FULL CONTRACT OK", out)


if __name__ == "__main__":
    unittest.main()
