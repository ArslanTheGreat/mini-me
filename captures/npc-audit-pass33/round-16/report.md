# NPC audit pass 33 round 16 - People.sit guards People.stand call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.sit called People.stand(model, seat) raw, so a stand error could error sit.
- **Fix:** People.sit wraps the People.stand call inside pcall and returns nil on failure.
- **Proof method:** `scripts/test/test_npc_pass33_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round16.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round16_guard (scripts.test.test_npc_pass33_round16.NpcPass33Round16.test_round16_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round16_guard (scripts.test.test_npc_pass33_round16.NpcPass33Round16.test_round16_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
