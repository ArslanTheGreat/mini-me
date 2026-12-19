# NPC audit pass 20 round 10 - Deep Well girls get a three-line dialog exchange

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Mica Vale and Pippa Posy each had one long line (59 and 72 letters) that NpcTalk clipped, and buildGirl passed only girl.line.
- **Fix:** DeepWell.GIRLS adds line2 and line3 for both girls and buildGirl passes all three; the first lines are short (42 and 43 letters).
- **Proof method:** `scripts/test/test_npc_pass20_round10.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round10.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
