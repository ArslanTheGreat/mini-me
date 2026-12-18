# NPC audit pass 18 round 09 - People.turnBody reads the root Position inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.turnBody read root.Position raw, so a malformed root errored the turn.
- **Fix:** Read root.Position inside pcall and return when the read fails or the value is not finite.
- **Proof method:** `scripts/test/test_npc_pass18_round09.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix (Guidance keeps its map branches). This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass18_round09.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
