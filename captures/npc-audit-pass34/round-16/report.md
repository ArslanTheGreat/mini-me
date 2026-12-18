# NPC audit pass 34 round 16 - People.walkLoop guards place call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.walkLoop called place with the first lookAt frame raw, so a place error could error the walker setup.
- **Fix:** People.walkLoop wraps the walker place call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass34_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round16.py` (fix commit `d91df526d`)
- **Before fix:** exit 1 (`FAIL: test_round16_guard (scripts.test.test_npc_pass34_round16.NpcPass34Round16.test_round16_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass34/focused-pass34.log`)
- **Regression:** all NPC tests passed (`Ran 692 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round16_guard (scripts.test.test_npc_pass34_round16.NpcPass34Round16.test_round16_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
