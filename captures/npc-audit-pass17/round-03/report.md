# NPC audit pass 17 round 03 - People.place guards the root IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.place called root:IsA raw, so a malformed root errored placement.
- **Fix:** Call root:IsA inside pcall and return when the read fails or the value is not a BasePart.
- **Proof method:** `scripts/test/test_npc_pass17_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass17_round03.py`
- **Before fix:** exit 1 (FAILED failures=1)
- **After fix:** exit 0 (Ran 1 test OK)
