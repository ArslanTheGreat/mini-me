# NPC audit pass 18 round 19 - TalkBox.giveWalkBack guards the humanoid Parent and WalkSpeed write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.giveWalkBack read hum.Parent and wrote hum.WalkSpeed raw, so a malformed Humanoid errored the walk restore.
- **Fix:** Read hum.Parent inside pcall and write the saved walk speed inside pcall when the humanoid is still alive.
- **Proof method:** `scripts/test/test_npc_pass18_round19.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round19.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
