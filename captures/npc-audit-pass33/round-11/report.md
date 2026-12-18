# NPC audit pass 33 round 11 - TownFolk.pathClear guards farFromOccupied call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.pathClear called farFromOccupied raw in the clear condition, so a distance check error could error pathClear.
- **Fix:** TownFolk.pathClear wraps the farFromOccupied call inside pcall and checks okFar and farOk.
- **Proof method:** `scripts/test/test_npc_pass33_round11.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round11.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round11_guard (scripts.test.test_npc_pass33_round11.NpcPass33Round11.test_round11_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round11_guard (scripts.test.test_npc_pass33_round11.NpcPass33Round11.test_round11_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
