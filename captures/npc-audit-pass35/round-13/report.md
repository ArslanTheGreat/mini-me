# NPC audit pass 35 round 13 - People.stand guards rigOf and eyesOf calls inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.stand called rigOf(model) and eyesOf(model) raw when building the entry, so a lookup error could error stand.
- **Fix:** People.stand wraps rigOf and eyesOf inside pcall and uses nil on failure.
- **Proof method:** `scripts/test/test_npc_pass35_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass35_round13.py` (fix commit `4737f3189`)
- **Before fix:** exit 1 (`FAIL: test_round13_guard (scripts.test.test_npc_pass35_round13.NpcPass35Round13.test_round13_guard)`; baseline 20 tests had 17 failures and 3 slice errors)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass35/focused-pass35.log`)
- **Regression:** all NPC tests passed (`Ran 712 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round13_guard (scripts.test.test_npc_pass35_round13.NpcPass35Round13.test_round13_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
