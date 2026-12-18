# NPC audit pass 26 round 14 - TownFolk.start guards the clearAt clearance report call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start called clearAt for the build report raw, so a failed clearance call could error the town build late in the person loop.
- **Fix:** TownFolk.start wraps the clearAt clearance report call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass26_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round14.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
