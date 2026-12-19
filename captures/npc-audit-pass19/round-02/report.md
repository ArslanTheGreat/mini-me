# NPC audit pass 19 round 02 - People.animateIdle reads the root Position inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.animateIdle read entry.root.Position raw, so a malformed root errored the idle loop.
- **Fix:** Read entry.root.Position inside pcall and keep the idle yaw when the read fails.
- **Proof method:** `scripts/test/test_npc_pass19_round02.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round02.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
