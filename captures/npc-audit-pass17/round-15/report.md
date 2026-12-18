# NPC audit pass 17 round 15 - Guidance.creatureDown guards a non-table daily list and slot

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.creatureDown indexed s.daily[2] raw, so a corrupt daily list or slot errored a creature kill.
- **Fix:** Replace a non-table s.daily with an empty table and a non-table slot with a blank slot before the win check.
- **Proof method:** `scripts/test/test_npc_pass17_round15.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round15.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
