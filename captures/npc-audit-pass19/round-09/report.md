# NPC audit pass 19 round 09 - NpcTalk.inTownFolk guards the parent Name and Parent reads inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.inTownFolk read model.Parent and parent.Name raw, so a malformed parent errored the person check.
- **Fix:** Read the model parent and each parent Name and Parent inside pcall and fail closed.
- **Proof method:** `scripts/test/test_npc_pass19_round09.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round09.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
