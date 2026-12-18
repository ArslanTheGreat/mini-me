# NPC audit pass 38 round 04 - TownFolk.start guards no floor under loop start print inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start printed the no floor under loop start skip raw, so a print error could stop placing people.
- **Fix:** TownFolk.start wraps that skip print inside pcall.
- **Proof method:** `scripts/test/test_npc_pass38_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass38_round04.py` (fix commit `bb489eb91`; renumbered to pass 38 in `19b85044b` when origin closed pass 37)
- **Before fix:** exit 1 (baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass38/focused-pass38.log`)
- **Regression:** all NPC tests passed (`Ran 772 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round04_guard (scripts.test.test_npc_pass38_round04.NpcPass38Round04.test_round04_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
