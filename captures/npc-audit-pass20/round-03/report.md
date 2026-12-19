# NPC audit pass 20 round 03 - Nell gets a three-line dialog exchange

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Nell had one dialog line, so the talk box closed after a single sentence.
- **Fix:** Nell now has three short lines: lantern and Glimmer, light in the dark and Glimmer up her sleeve.
- **Proof method:** `scripts/test/test_npc_pass20_round03.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round03.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
