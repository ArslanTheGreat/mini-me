# NPC audit pass 19 round 12 - NpcTalk.start guards the prompt Triggered connect inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.start called prompt.Triggered:Connect raw, so a bad prompt errored the prompt setup.
- **Fix:** Wrap the prompt Triggered connect inside pcall and mark the prompt wired only on success.
- **Proof method:** `scripts/test/test_npc_pass19_round12.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round12.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
