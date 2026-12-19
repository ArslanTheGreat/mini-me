# NPC audit pass 18 round 06 - People.walkLoop guards the root IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.walkLoop called root:IsA raw, so a malformed root errored the walker setup.
- **Fix:** Call root:IsA inside pcall and accept the walker only when the root is a validated BasePart.
- **Proof method:** `scripts/test/test_npc_pass18_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round06.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
