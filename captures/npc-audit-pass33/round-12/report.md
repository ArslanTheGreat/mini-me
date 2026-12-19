# NPC audit pass 33 round 12 - TownFolk.cacheDoors guards string.lower call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.cacheDoors lowered a door name raw after the string type check, so a lower error could stop the door scan.
- **Fix:** TownFolk.cacheDoors wraps string.lower(rawName) inside pcall and keeps the string type guard.
- **Proof method:** `scripts/test/test_npc_pass33_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round12.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round12_guard (scripts.test.test_npc_pass33_round12.NpcPass33Round12.test_round12_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round12_guard (scripts.test.test_npc_pass33_round12.NpcPass33Round12.test_round12_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
