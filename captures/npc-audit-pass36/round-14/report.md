# NPC audit pass 36 round 14 - TownFolk.start guards the walker loop condition read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start read cfg.loop raw again in the occupied-point branch, so a throwing loop field could error the town build after placement.
- **Fix:** TownFolk.start wraps the walker loop condition read inside pcall.
- **Proof method:** `scripts/test/test_npc_pass36_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass36_round14.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
