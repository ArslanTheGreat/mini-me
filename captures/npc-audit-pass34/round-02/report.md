# NPC audit pass 34 round 02 - DeepWell spawnGirls guards spot offset add inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell spawnGirls added the spot offset to the portal point raw, so a bad portal value or offset could stop girl spawning.
- **Fix:** DeepWell spawnGirls wraps the portal plus offset add inside pcall and skips a failed spot.
- **Proof method:** `scripts/test/test_npc_pass34_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass34_round02.py` (fix commit `d91df526d`)
- **Before fix:** exit 1 (`FAIL: test_round02_guard (scripts.test.test_npc_pass34_round02.NpcPass34Round02.test_round02_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass34/focused-pass34.log`)
- **Regression:** all NPC tests passed (`Ran 692 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round02_guard (scripts.test.test_npc_pass34_round02.NpcPass34Round02.test_round02_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
