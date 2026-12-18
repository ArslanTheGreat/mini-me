# NPC audit pass 28 round 07 - NpcTalk triggered handler guards the old speaker Parent check inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk's triggered handler read the old speaker Parent raw before clearing the old line, so a malformed old speaker could error the talk press.
- **Fix:** NpcTalk's triggered handler wraps the old speaker Parent check inside pcall.
- **Proof method:** `scripts/test/test_npc_pass28_round07.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass28_round07.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
