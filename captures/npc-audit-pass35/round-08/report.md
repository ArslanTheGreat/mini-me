# NPC audit pass 35 round 08 - NpcTalk triggered handler guards the speaker Name read and linesFor call inside pcall

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk's triggered handler read model.Name and called linesFor raw, so a failed name read or line lookup could error the talk press.
- **Fix:** NpcTalk's triggered handler wraps the speaker Name read and linesFor call inside pcall.
- **Proof method:** `scripts/test/test_npc_pass35_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass35_round08.py` (fix commit `ec4db2531`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
- **Regression:** all NPC tests up to this round passed (`OK (skipped=172)`)
