# NPC audit pass 19 round 05 - People.turnBody guards the root CFrame read and Lerp write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People.turnBody read and wrote root.CFrame raw, so a malformed root errored the turn apply.
- **Fix:** Wrap the root.CFrame Lerp read and write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass19_round05.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round05.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
