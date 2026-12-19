# NPC audit pass 18 round 02 - People.build guards the torso IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called torso:IsA raw, so a malformed torso errored the build.
- **Fix:** Call torso:IsA inside pcall and tint the torso only when the call succeeds and it is a BasePart.
- **Proof method:** `scripts/test/test_npc_pass18_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round02.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
