# NPC audit pass 19 round 04 - People.turnBody guards the root Parent read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.turnBody read root.Parent raw, so a malformed root errored the body turn.
- **Fix:** Read root.Parent inside pcall and return when the parent read fails.
- **Proof method:** `scripts/test/test_npc_pass19_round04.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round04.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
