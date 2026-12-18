# NPC audit pass 16 round 10 - NpcTalk Triggered guards the remote IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk Triggered called remote:IsA raw, so a malformed remote errored the talk handler.
- **Fix:** Call remote:IsA inside pcall and return when the read fails or is not a RemoteEvent.
- **Proof method:** `scripts/test/test_npc_pass16_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical where they already match (Guidance keeps its map branches with the same fix). This is code/test proof, not Play proof.
- **Fix commit:** `aba5500e`
- **Test:** `scripts/test/test_npc_pass16_round10.py`
- **Before fix:** exit 1 (20 pass 16 tests: 19 rounds 2-20 failed or errored on old source)
- **After fix:** exit 0 (Ran 20 tests OK)
