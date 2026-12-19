# NPC audit pass 45 round 16 - TownFolk aborts build on stationary findSpot error

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** The stationary findSpot call was not protected, so one bad call could abort the whole town build.
- **Fix:** The stationary branch wraps findSpot in pcall and sets sx, sz nil when it fails so the build skips that person cleanly.
- **Proof method:** `scripts/test/test_npc_pass45_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass45_round16.py` (fix/tests commit `cd40963a5`)
- **Before fix:** exit 1 (per-round test failed; combined baseline 20 tests, 20 failures)
- **After fix:** exit 0 (Ran 1 test OK; see `captures/npc-audit-pass45/focused-pass45.log`)
- **Regression:** all NPC tests passed (`Ran 912 tests in 1.065s OK (skipped=172)` on this VM)

BEFORE FIX:
FAIL: test_round16_fault (scripts.test.test_npc_pass45_round16.NpcPass45Round16.test_round16_fault)

AFTER FIX:
OK (Ran 1 test; full focused run Ran 20 tests OK)
