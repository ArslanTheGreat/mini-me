# NPC audit pass 16 round 09 - NpcTalk.start sanitizes a corrupt SECOND_PRESS

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk Triggered compared now with SECOND_PRESS raw, so a corrupt window errored the second-press test.
- **Fix:** Reset a non-number, non-finite or non-positive SECOND_PRESS to 12 in start.
- **Proof method:** `scripts/test/test_npc_pass16_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical where they already match (Guidance keeps its map branches with the same fix). This is code/test proof, not Play proof.
- **Fix commit:** `aba5500e`
- **Test:** `scripts/test/test_npc_pass16_round09.py`
- **Before fix:** exit 1 (20 pass 16 tests: 19 rounds 2-20 failed or errored on old source)
- **After fix:** exit 0 (Ran 20 tests OK)
