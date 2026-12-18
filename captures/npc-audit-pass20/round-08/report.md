# NPC audit pass 20 round 08 - Pip gets a three-line dialog exchange

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Pip had one dialog line and it was 47 letters, so NpcTalk clipped the final 'Me.' off.
- **Fix:** Pip now has three short lines, with the first rewritten to 'I keep this Wellmouth street clean. Me.' at 40 letters.
- **Proof method:** `scripts/test/test_npc_pass20_round08.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round08.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
