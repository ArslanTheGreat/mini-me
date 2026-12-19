# NPC audit pass 19 round 20 - DeepWell.pulse delayed light restore guards the Brightness write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** DeepWell.pulse bumpLight wrote item.Brightness raw in the delayed restore, so a malformed PointLight errored the task.
- **Fix:** Wrap the delayed item.Brightness restore inside pcall while keeping the parent check.
- **Proof method:** `scripts/test/test_npc_pass19_round20.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round20.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
