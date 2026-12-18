# NPC audit pass 16 round 13 - TalkBox.watch guards the live remote IsA inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.watch called live:IsA raw on the HG_Talk child, so a malformed entry errored the watch loop.
- **Fix:** Call live:IsA inside pcall and bind only a validated RemoteEvent.
- **Proof method:** `scripts/test/test_npc_pass16_round13.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical where they already match (Guidance keeps its map branches with the same fix). This is code/test proof, not Play proof.
- **Fix commit:** `aba5500e`
- **Test:** `scripts/test/test_npc_pass16_round13.py`
- **Before fix:** exit 1 (20 pass 16 tests: 19 rounds 2-20 failed or errored on old source)
- **After fix:** exit 0 (Ran 20 tests OK)
