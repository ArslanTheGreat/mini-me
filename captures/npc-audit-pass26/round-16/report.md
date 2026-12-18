# NPC audit pass 26 round 16 - TownFolk.start guards the cfg.x and cfg.z reads inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start read cfg.x and cfg.z raw for each person, so a throwing cfg field could error the town build instead of skipping that person.
- **Fix:** TownFolk.start wraps the cfg.x and cfg.z reads inside pcall and skips a failing person.
- **Proof method:** `scripts/test/test_npc_pass26_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass26_round16.py` (fix commit `927954c60`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
