# NPC audit pass 24 round 16 - TownFolk.start guards the People.sit and People.walkLoop calls inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TownFolk.start called People.sit and People.walkLoop raw, so a failed sitter or walker setup could error the town build and skip later people.
- **Fix:** TownFolk.start wraps the People.sit and People.walkLoop calls inside pcall.
- **Proof method:** `scripts/test/test_npc_pass24_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round16.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
