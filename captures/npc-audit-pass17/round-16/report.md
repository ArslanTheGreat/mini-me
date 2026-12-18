# NPC audit pass 17 round 16 - Guidance.sweepCheck guards a non-table daily slot

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.sweepCheck indexed s.daily[3] raw, so a corrupt daily list or slot errored the sweep reward.
- **Fix:** Replace a non-table s.daily with an empty table and a non-table slot with a blank slot before the win check.
- **Proof method:** `scripts/test/test_npc_pass17_round16.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round16.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
