# NPC audit pass 33 round 18 - People.stand guards place call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.stand called place(model, safeHome) raw, so a place error could error stand before tracking.
- **Fix:** People.stand wraps the place call inside pcall and keeps the line.
- **Proof method:** `scripts/test/test_npc_pass33_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round18.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round18_guard (scripts.test.test_npc_pass33_round18.NpcPass33Round18.test_round18_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round18_guard (scripts.test.test_npc_pass33_round18.NpcPass33Round18.test_round18_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
