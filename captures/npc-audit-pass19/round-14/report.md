# NPC audit pass 19 round 14 - TalkBox.giveWalkBack reads the WalkSpeed for TalkWalk inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.giveWalkBack read hum.WalkSpeed raw for the TalkWalk attribute, so a malformed Humanoid errored the walk restore tail.
- **Fix:** Read hum.WalkSpeed inside pcall and set TalkWalk to -1 on a failed read.
- **Proof method:** `scripts/test/test_npc_pass19_round14.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round14.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
