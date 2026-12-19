# NPC audit pass 18 round 14 - DeepWell.spawnGirls guards a non-table GIRLS list and entry

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.spawnGirls iterated DeepWell.GIRLS raw and indexed girl.id, so a corrupt list or entry errored the girl spawn.
- **Fix:** Use an empty list unless GIRLS is a table and skip a non-table or non-string-id entry before reading its spot.
- **Proof method:** `scripts/test/test_npc_pass18_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round14.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
