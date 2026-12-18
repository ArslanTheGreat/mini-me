# NPC audit pass 26 round 15 - TownFolk.start guards the nearestDoorway call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start called nearestDoorway raw for the build report, so a failed doorway lookup could error the town build late in the person loop.
- **Fix:** TownFolk.start wraps the nearestDoorway call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass26_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round15.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
