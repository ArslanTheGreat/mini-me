# NPC audit pass 19 round 07 - NpcTalk triggered handler guards the oldSaid IsA check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk trigger read oldSaid:IsA("StringValue") raw when switching speaker, so a malformed old line errored the talk.
- **Fix:** Call oldSaid:IsA inside pcall and clear oldSaid.Value only for a validated StringValue.
- **Proof method:** `scripts/test/test_npc_pass19_round07.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round07.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
