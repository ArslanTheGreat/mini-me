# NPC audit pass 16 round 17 - DeepWell.rollRank guards corrupt RANKS and RATES

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.rollRank iterated RANKS and added RATES[rank] raw, so a corrupt table or non-number rate errored the roll.
- **Fix:** Use table guards for RANKS and RATES and treat a non-number rate as zero.
- **Proof method:** `scripts/test/test_npc_pass16_round17.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical where they already match (Guidance keeps its map branches with the same fix). This is code/test proof, not Play proof.
- **Fix commit:** `aba5500e`
- **Test:** `scripts/test/test_npc_pass16_round17.py`
- **Before fix:** exit 1 (20 pass 16 tests: 19 rounds 2-20 failed or errored on old source)
- **After fix:** exit 0 (Ran 20 tests OK)
