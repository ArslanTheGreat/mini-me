# NPC audit pass 16 round 19 - DeepWell.endPaidPull sanitizes a corrupt PULL_COOLDOWN

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.endPaidPull added PULL_COOLDOWN raw to os.clock, so a corrupt cooldown errored the ready-time store.
- **Fix:** Reset a non-number, non-finite or negative cooldown to 0.5 before storing.
- **Proof method:** `scripts/test/test_npc_pass16_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical where they already match (Guidance keeps its map branches with the same fix). This is code/test proof, not Play proof.
- **Fix commit:** `aba5500e`
- **Test:** `scripts/test/test_npc_pass16_round19.py`
- **Before fix:** exit 1 (20 pass 16 tests: 19 rounds 2-20 failed or errored on old source)
- **After fix:** exit 0 (Ran 20 tests OK)
