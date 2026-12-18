# NPC audit pass 28 round 03 - People.build guards desc:Destroy calls inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called desc:Destroy() raw in the failure, retry-failure and success paths, so a failed destroy could error the build.
- **Fix:** People.build wraps all three desc:Destroy() calls inside pcall.
- **Proof method:** `scripts/test/test_npc_pass28_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round03.py` (fix commit `78e58e0d1`)
- **Before fix:** exit 1 (`FAIL: test_round03_guard (scripts.test.test_npc_pass28_round03.NpcPass28Round03.test_round03_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass28/focused-pass28.log`)
- **Regression:** all NPC tests up to this round passed (`Ran 572 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round03_guard (scripts.test.test_npc_pass28_round03.NpcPass28Round03.test_round03_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
