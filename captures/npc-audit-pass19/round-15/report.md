# NPC audit pass 19 round 15 - TalkBox.humanoid reads player.Character inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.humanoid read player.Character raw, so a malformed player errored the humanoid lookup.
- **Fix:** Read player.Character inside pcall and return nil when the read fails.
- **Proof method:** `scripts/test/test_npc_pass19_round15.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round15.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
