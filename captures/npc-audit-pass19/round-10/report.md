# NPC audit pass 19 round 10 - NpcTalk.isPerson guards the DeepWellGirls parent reads inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.isPerson read model.Parent and parent.Name raw in the girls loop, so a malformed parent errored the person check.
- **Fix:** Read the start parent and each parent Name and Parent inside pcall and keep the girls skip.
- **Proof method:** `scripts/test/test_npc_pass19_round10.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round10.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
