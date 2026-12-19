# NPC audit pass 24 round 12 - People.place guards the model PivotTo call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.place called model:PivotTo raw, so a failed pivot could error stand or walkLoop placement.
- **Fix:** People.place wraps the model PivotTo call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass24_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass24_round12.py` (fix commit `146f662eb`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=12)`)
