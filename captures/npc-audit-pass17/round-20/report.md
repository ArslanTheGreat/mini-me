# NPC audit pass 17 round 20 - DeepWell.push guards a non-table GIRLS list

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.push iterated DeepWell.GIRLS raw, so a non-table GIRLS list errored the collection mirror.
- **Fix:** Use an empty list unless GIRLS is a table and skip a non-table or non-string-id entry.
- **Proof method:** `scripts/test/test_npc_pass17_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round20.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
