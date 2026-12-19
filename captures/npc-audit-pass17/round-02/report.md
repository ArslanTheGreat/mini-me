# NPC audit pass 17 round 02 - People.build guards the root PrimaryPart IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.build called root:IsA raw when choosing the PrimaryPart, so a malformed root errored the build.
- **Fix:** Call root:IsA inside pcall and set PrimaryPart only when the call succeeds and the root is a BasePart.
- **Proof method:** `scripts/test/test_npc_pass17_round02.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round02.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
