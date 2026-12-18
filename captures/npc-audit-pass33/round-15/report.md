# NPC audit pass 33 round 15 - People.stand guards untrack call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.stand called untrack(model) raw before inserting the new stand entry, so an untrack error could error stand.
- **Fix:** People.stand wraps the untrack call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass33_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round15.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round15_guard (scripts.test.test_npc_pass33_round15.NpcPass33Round15.test_round15_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round15_guard (scripts.test.test_npc_pass33_round15.NpcPass33Round15.test_round15_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
