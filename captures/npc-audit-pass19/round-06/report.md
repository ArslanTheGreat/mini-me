# NPC audit pass 19 round 06 - People heartbeat reads the HG_TalkHold attribute inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** People heartbeat read entry.model:GetAttribute("HG_TalkHold") raw, so a malformed model errored the heartbeat.
- **Fix:** Read the HG_TalkHold attribute inside pcall and treat a failed read as no hold.
- **Proof method:** `scripts/test/test_npc_pass19_round06.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round06.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
