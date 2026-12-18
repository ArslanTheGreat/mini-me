# NPC audit pass 34 round 17 - People.build guards part lookups inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build looked up head, arm and leg parts raw before guarded writes, so a lookup error could error the build.
- **Fix:** People.build wraps the head, arm and leg part lookups inside pcall and clears a missing part.
- **Proof method:** `scripts/test/test_npc_pass34_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round17.py` (fix commit `d91df526d`)
- **Before fix:** exit 1 (`FAIL: test_round17_guard (scripts.test.test_npc_pass34_round17.NpcPass34Round17.test_round17_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass34/focused-pass34.log`)
- **Regression:** all NPC tests passed (`Ran 692 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round17_guard (scripts.test.test_npc_pass34_round17.NpcPass34Round17.test_round17_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
