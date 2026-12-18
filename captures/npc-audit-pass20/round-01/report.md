# NPC audit pass 20 round 01 - Marlow gets a three-line dialog exchange

- **Status:** `TEST ONLY`. 0 Studio Play frames.
- **Fault found:** Marlow had one dialog line, so the talk box closed after a single sentence.
- **Fix:** Marlow now has three short lines: tools, Glimmer and a dry lantern, each at most 46 letters.
- **Proof method:** `scripts/test/test_npc_pass20_round01.py` failed on the pre-fix tree and passed after the fix. BETA and map copies carry the same fix. This is code/test proof, not Play proof.
- **Test:** `scripts/test/test_npc_pass20_round01.py`
- **Before fix:** exit 1
- **After fix:** exit 0 (Ran 1 test OK)
