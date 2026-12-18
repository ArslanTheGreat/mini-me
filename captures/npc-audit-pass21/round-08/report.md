# NPC audit pass 21 round 08 - NpcTalk.clipLine measures UTF-8 characters, not bytes

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** NpcTalk.clipLine counted bytes, so a 30-letter accented line was clipped early as if it were over 46 letters.
- **Fix:** NpcTalk.clipLine counts UTF-8 characters with lineTooLong and clipLineChars instead of counting bytes.
- **Proof method:** `scripts/test/test_npc_pass21_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round08.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
