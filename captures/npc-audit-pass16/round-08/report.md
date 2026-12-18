# NPC audit pass 16 round 08 - NpcTalk.start sanitizes a corrupt MAX_LINE

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start left MAX_LINE raw, so a corrupt cap errored clipLine comparisons and length math.
- **Fix:** Reset a non-number, non-finite or sub-one MAX_LINE to 46 and floor it in start.
- **Proof method:** `scripts/test/test_npc_pass16_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical where they already match (Guidance keeps its map branches with the same fix). This is code/test proof, not Play proof.
- **Fix commit:** `aba5500e`
- **Test:** `scripts/test/test_npc_pass16_round08.py`
- **Before fix:** exit 1 (20 pass 16 tests: 19 rounds 2-20 failed or errored on old source)
- **After fix:** exit 0 (Ran 20 tests OK)
