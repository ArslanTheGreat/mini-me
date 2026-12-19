# NPC audit pass 16 round 20 - DeepWell.rollOnce guards an empty or non-table GIRLS

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.rollOnce called NextInteger(1, #GIRLS) raw, so an empty or non-table GIRLS list errored every pull.
- **Fix:** Use a table guard for GIRLS, return a refused result when empty, and index the checked list.
- **Proof method:** `scripts/test/test_npc_pass16_round20.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical where they already match (Guidance keeps its map branches with the same fix). This is code/test proof, not Play proof.
- **Fix commit:** `aba5500e`
- **Test:** `scripts/test/test_npc_pass16_round20.py`
- **Before fix:** exit 1 (20 pass 16 tests: 19 rounds 2-20 failed or errored on old source)
- **After fix:** exit 0 (Ran 20 tests OK)
