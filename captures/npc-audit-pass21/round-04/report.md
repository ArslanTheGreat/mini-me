# NPC audit pass 21 round 04 - TalkBox shortName drops trailing comma, semicolon and colon

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.shortName left a trailing comma, semicolon or colon in the revealed speaker name.
- **Fix:** TalkBox.shortName trims trailing comma, semicolon and colon from clipped and short speaker names.
- **Proof method:** `scripts/test/test_npc_pass21_round04.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round04.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
