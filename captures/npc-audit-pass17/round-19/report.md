# NPC audit pass 17 round 19 - DeepWell.rankAtLeast rejects an unknown rank or floor letter

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.rankAtLeast compared order[rank] and order[floorLetter] raw, so an unknown rank or floor errored the pity check.
- **Fix:** Read both order rows, return false unless both are numbers, then compare.
- **Proof method:** `scripts/test/test_npc_pass17_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round19.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
