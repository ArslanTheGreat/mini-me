# NPC audit pass 29 round 16 - TownFolk.start guards the loop path sample scan inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start called pathSamples raw while reserving walker trail points, so a failed sample scan could error the occupied-point loop.
- **Fix:** TownFolk.start wraps the loop path sample scan inside pcall.
- **Proof method:** `scripts/test/test_npc_pass29_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass29_round16.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
