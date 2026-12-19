# NPC audit pass 16 round 02 - People.build guards the model IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called model:IsA and FindFirstChildOfClass on the creation result raw, so a malformed return errored the build.
- **Fix:** Guard model:IsA and FindFirstChildOfClass inside pcall and refuse when either fails.
- **Proof method:** `scripts/test/test_npc_pass16_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies are byte-identical where they already match (Guidance keeps its map branches with the same fix). This is code/test proof, not Play proof.
- **Fix commit:** `aba5500e`
- **Test:** `scripts/test/test_npc_pass16_round02.py`
- **Before fix:** exit 1 (20 pass 16 tests: 19 rounds 2-20 failed or errored on old source)
- **After fix:** exit 0 (Ran 20 tests OK)
