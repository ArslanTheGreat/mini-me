# NPC audit pass 19 round 17 - TalkBox.say guards the row text writes inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.say wrote rows[index].Text raw, so a malformed row label errored the talk show.
- **Fix:** Wrap each row text write inside pcall.
- **Proof method:** `scripts/test/test_npc_pass19_round17.py` failed on the pre-fix tree (`captures/npc-audit-pass19/failing-first.log`) and passed after the fix. BETA and map copies are byte-identical. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass19_round17.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
