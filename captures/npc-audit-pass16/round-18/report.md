# NPC audit pass 16 round 18 - DeepWell.beginPaidPull sanitizes a corrupt nextPullAt entry

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.beginPaidPull compared now with a raw stored ready time, so a corrupt entry errored the cooldown check.
- **Fix:** Treat a non-number or non-finite ready time as zero before the comparison.
- **Proof method:** `scripts/test/test_npc_pass16_round18.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical where they already match (Guidance keeps its map branches with the same fix). This is code/test proof, not Play proof.
- **Fix commit:** `aba5500e`
- **Test:** `scripts/test/test_npc_pass16_round18.py`
- **Before fix:** exit 1 (20 pass 16 tests: 19 rounds 2-20 failed or errored on old source)
- **After fix:** exit 0 (Ran 20 tests OK)
