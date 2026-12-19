# NPC audit pass 24 round 14 - TownFolk.start guards the People.build call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start called People.build raw, so one failed build could error the whole town build instead of skipping that person.
- **Fix:** TownFolk.start wraps the People.build call inside pcall and skips a failed person.
- **Proof method:** `scripts/test/test_npc_pass24_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round14.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
