# NPC audit pass 19 round 11 - NpcTalk.start guards the OnServerEvent connect inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start called remote.OnServerEvent:Connect raw, so a bad remote event errored the talk setup.
- **Fix:** Wrap the OnServerEvent connect inside pcall and store wiredRemote and remoteConnection only on success; retry on failure.
- **Proof method:** `scripts/test/test_npc_pass19_round11.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round11.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
