# NPC audit pass 33 round 05 - DeepWell buildPortal guards pulse colour writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell buildPortal wrote face, faceLight and beam Color raw in the pulse loop, so one failed write could stop the pulse.
- **Fix:** DeepWell buildPortal wraps the three pulse colour writes inside pcall.
- **Proof method:** `scripts/test/test_npc_pass33_round05.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass33_round05.py` (fix commit `c7025ce9c`)
- **Before fix:** exit 1 (`FAIL: test_round05_guard (scripts.test.test_npc_pass33_round05.NpcPass33Round05.test_round05_guard)`)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass33/focused-pass33.log`)
- **Regression:** all NPC tests passed (`Ran 672 tests OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round05_guard (scripts.test.test_npc_pass33_round05.NpcPass33Round05.test_round05_guard)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
