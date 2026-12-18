# NPC audit pass 37 round 06 - NpcTalk closed handler guards the previous speaker Parent read inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk's closed handler read previous.who.Parent raw, so a malformed previous speaker could error the close message cleanup.
- **Fix:** NpcTalk's closed handler wraps the previous speaker Parent read inside pcall.
- **Proof method:** `scripts/test/test_npc_pass37_round06.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass37_round06.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
