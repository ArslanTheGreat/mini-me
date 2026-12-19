# NPC audit pass 19 round 13 - NpcTalk triggered handler guards the said line write inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk trigger wrote said.Value raw for the talk lines, so a malformed line container errored the talk.
- **Fix:** Wrap the said.Value line write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass19_round13.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round13.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
