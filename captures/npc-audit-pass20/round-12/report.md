# NPC audit pass 20 round 12 - NpcTalk role fallback and default have three short lines

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Eight NpcTalk.LINES roles and NpcTalk.DEFAULT had only two lines, so a fallback NPC gave a shorter exchange than a named one.
- **Fix:** All nine roles and DEFAULT now have three unique lines of 46 letters or less.
- **Proof method:** `scripts/test/test_npc_pass20_round12.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round12.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
