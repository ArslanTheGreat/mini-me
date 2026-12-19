# NPC audit pass 16 round 14 - Guidance.publishDaily guards a non-table daily slot

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Guidance.publishDaily indexed s.daily and slot fields raw, so a corrupt daily list or slot errored the publish tick.
- **Fix:** Replace a non-table s.daily with an empty table and replace a non-table slot with a blank slot.
- **Proof method:** `scripts/test/test_npc_pass16_round14.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical where they already match (Guidance keeps its map branches with the same fix). This is code/test proof, not Play proof.
- **Fix commit:** `aba5500e`
- **Test:** `scripts/test/test_npc_pass16_round14.py`
- **Before fix:** exit 1 (20 pass 16 tests: 19 rounds 2-20 failed or errored on old source)
- **After fix:** exit 0 (Ran 20 tests OK)
