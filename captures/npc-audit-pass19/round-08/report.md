# NPC audit pass 19 round 08 - NpcTalk.nameFor reads the humanoid DisplayName inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.nameFor read humanoid.DisplayName raw, so a malformed Humanoid errored the name reveal.
- **Fix:** Read humanoid.DisplayName inside pcall and fall back to an empty display name.
- **Proof method:** `scripts/test/test_npc_pass19_round08.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round08.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
