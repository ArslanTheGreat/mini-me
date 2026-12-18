# NPC audit pass 21 round 03 - TalkBox shortName breaks long names at a word boundary

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** TalkBox.shortName split a long speaker name in the middle of a word and put it on the name line.
- **Fix:** TalkBox.shortName cuts a long speaker name at the last space within MAX_NAME before adding dots.
- **Proof method:** `scripts/test/test_npc_pass21_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass21_round03.py` (fix commit `eab0cb463`)
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
